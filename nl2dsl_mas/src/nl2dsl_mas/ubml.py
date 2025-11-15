"""UBML MCP Server

This server exposes UBML schemas and reference docs to LLM clients via MCP.

How to run (development):
  uv run mcp dev src/nl2dsl_mas/ubml.py
"""

from __future__ import annotations

from pathlib import Path
from typing import Iterator, List, Any
import json
import os
from jsonschema import Draft202012Validator, ValidationError
import re
from collections import Counter
import math
import os
from dotenv import load_dotenv

# 优先从 src/ubml_graphrag/.env 加载配置（统一行为）
_project_root = Path(__file__).resolve().parents[2]
_graphrag_env = _project_root / "src" / "ubml_graphrag" / ".env"
if _graphrag_env.exists():
	load_dotenv(dotenv_path=_graphrag_env, override=True)
else:
	# 回退到仓库根 .env
	_root_env = _project_root / ".env"
	if _root_env.exists():
		load_dotenv(dotenv_path=_root_env, override=True)

import chromadb
from chromadb.utils import embedding_functions

from mcp.server.fastmcp import FastMCP
import logging

# # Configure verbose logging to help debugging MCP/GraphRAG calls
# logging.basicConfig(
# 	level=logging.DEBUG,
# 	format='[%(asctime)s] %(levelname)s %(name)s: %(message)s',
# )
# logger = logging.getLogger(__name__)
# logger.debug('UBML MCP server module imported')


# GraphRAG 集成
try:
	from nl2dsl_mas.graphrag_wrapper import (
		ensure_graphrag_initialized,
		run_graphrag_query,
		build_graphrag_index,
		get_index_stats,
	)
	GRAPHRAG_AVAILABLE = True
except ImportError:
	GRAPHRAG_AVAILABLE = False


# Instantiate FastMCP server
mcp = FastMCP(name="UBML MCP Server")


# ---------- Configuration and paths ----------
def _load_config() -> dict:
	cfg_path = Path(__file__).parent / "config" / "config.json"
	with cfg_path.open("r", encoding="utf-8") as f:
		return json.load(f)


_CFG = _load_config()
# Project root = repo root (src/nl2dsl_mas/ubml.py -> ../../)
_ROOT_DIR = Path(__file__).resolve().parents[2]

_SCHEMAS_DIR = (_ROOT_DIR / _CFG.get("schemas_directory", "schemas")).expanduser().resolve()
_REFERENCES_DIR = (_ROOT_DIR / _CFG.get("references_directory", "references")).expanduser().resolve()
_PROMPTS_DIR = (_ROOT_DIR / _CFG.get("prompts_directory", "prompts")).expanduser().resolve()
_CHROMA_PATH = (_ROOT_DIR / _CFG.get("chroma_path", ".chroma/ubml")).expanduser().resolve()
_EMBED_MODEL_DEFAULT = os.getenv("OPENAI_EMBEDDING_MODEL", "text-embedding-v4")


# ---------- Safe file helpers ----------
def _is_relative_to(child: Path, parent: Path) -> bool:
	try:
		child.relative_to(parent)
		return True
	except Exception:
		return False


def _iter_files(base: Path, suffixes: tuple[str, ...] | None = None) -> Iterator[Path]:
	if not base.exists() or not base.is_dir():
		return iter(())
	for p in base.iterdir():
		if p.name.startswith("."):
			continue
		if p.is_file():
			if suffixes is None or p.suffix.lower() in suffixes or p.name.endswith(tuple(suffixes or ())):
				yield p


def _walk_files(base: Path, suffixes: tuple[str, ...] | None = None) -> Iterator[Path]:
	if not base.exists() or not base.is_dir():
		return iter(())
	for p in base.rglob("*"):
		if p.name.startswith("."):
			continue
		if p.is_file():
			if suffixes is None or p.suffix.lower() in suffixes or p.name.endswith(tuple(suffixes or ())):
				yield p


def _read_text_safe(base: Path, relpath: str) -> str:
	target = (base / relpath).resolve()
	if not _is_relative_to(target, base):
		raise PermissionError("Access denied")
	if not target.exists():
		raise FileNotFoundError(relpath)
	if not target.is_file():
		raise IsADirectoryError(relpath)
	return target.read_text(encoding="utf-8")


def _load_json_safe(base: Path, relpath: str) -> Any:
	"""Load JSON file with safe traversal and descriptive errors."""
	text = _read_text_safe(base, relpath)
	try:
		return json.loads(text)
	except json.JSONDecodeError as e:
		raise ValueError(f"Invalid JSON in {relpath}: {e.msg} (line {e.lineno} col {e.colno})") from e


### -------- Simplified generic file chunking for RAG --------
def _iter_rag_source_files() -> Iterator[Path]:
	"""Yield text/JSON files from schemas, references (recursive), prompts (recursive)."""
	targets = [(_SCHEMAS_DIR, False), (_REFERENCES_DIR, True), (_PROMPTS_DIR, True)]
	exts = (".json", ".schema.json", ".md", ".txt")
	for base, recursive in targets:
		if not base.exists():
			continue
		iterable = base.rglob("*") if recursive else base.iterdir()
		for p in iterable:
			if p.is_file() and (p.suffix.lower() in exts or any(p.name.endswith(e) for e in exts)):
				if p.name.startswith('.'):
					continue
				yield p


def _json_to_multiline(data: Any) -> str | None:
	"""Flatten JSON data so each dict/list entry occupies one line."""
	if isinstance(data, dict):
		lines = [
			f"{k}: {json.dumps(v, ensure_ascii=False, separators=(',', ':'))}"
			for k, v in data.items()
		]
		return "\n".join(lines)
	if isinstance(data, list):
		items = [json.dumps(item, ensure_ascii=False, separators=(',', ':')) for item in data]
		return "\n".join(items)
	if data is None:
		return None
	return json.dumps(data, ensure_ascii=False, separators=(',', ':'))


def _split_text_with_overlap(text: str, max_chars: int, overlap_chars: int) -> list[str]:
	if not text:
		return []
	if len(text) <= max_chars:
		return [text]
	chunks: list[str] = []
	step = max(1, max_chars - max(0, min(overlap_chars, max_chars - 1)))
	idx = 0
	while idx < len(text):
		chunk = text[idx:idx + max_chars]
		chunks.append(chunk)
		if len(chunk) < max_chars:
			break
		idx += step
	return chunks


def _file_to_chunks(path: Path, max_chars: int = 1500, overlap_chars: int = 200) -> List[dict]:
	"""Convert one file into generic chunks.

	Strategy:
	  - JSON: add a summary chunk listing top-level keys; then treat raw text like markdown.
	  - Markdown/Text/Other: split by blank lines, merge until max_chars.
	  - Long paragraphs are sliced hard every max_chars.
	Returns list of {filename, section, text}.
	"""
	if _is_relative_to(path, _SCHEMAS_DIR):
		rel = path.relative_to(_SCHEMAS_DIR).as_posix()
	elif _is_relative_to(path, _REFERENCES_DIR):
		rel = path.relative_to(_REFERENCES_DIR).as_posix()
	elif _is_relative_to(path, _PROMPTS_DIR):
		rel = path.relative_to(_PROMPTS_DIR).as_posix()
	else:
		rel = path.name
	raw = path.read_text(encoding="utf-8", errors="ignore")
	chunks: List[dict] = []
	section_idx = 0
	json_data: Any | None = None
	if path.suffix.lower() in (".json", ".schema.json"):
		try:
			json_data = json.loads(raw)
		except Exception:
			json_data = None
		if isinstance(json_data, dict):
			keys = list(json_data.keys())
			summary = f"JSON keys: {', '.join(keys[:50])}" if keys else "JSON object"
			chunks.append({"filename": rel, "section": "summary", "text": summary})
		compressed_text = _json_to_multiline(json_data)
		if compressed_text:
			comp_chunks = _split_text_with_overlap(compressed_text, max_chars, overlap_chars)
			for idx, comp_text in enumerate(comp_chunks):
				section = "json:compressed" if len(comp_chunks) == 1 else f"json:compressed:{idx}"
				chunks.append({"filename": rel, "section": section, "text": comp_text})
	paragraphs = re.split(r"\n\s*\n", raw)
	buf: List[str] = []
	size = 0
	for para in paragraphs:
		para = para.strip()
		if not para:
			continue
		if len(para) > max_chars:
			# flush current buffer first
			if buf:
				combined = "\n\n".join(buf)
				chunks.append({"filename": rel, "section": f"chunk:{section_idx}", "text": combined})
				section_idx += 1
				buf = []
				size = 0
			# slice long paragraph with overlap
			step = max(1, max_chars - max(0, min(overlap_chars, max_chars - 1)))
			i = 0
			while i < len(para):
				part = para[i:i + max_chars]
				chunks.append({"filename": rel, "section": f"chunk:{section_idx}", "text": part})
				section_idx += 1
				if len(part) < max_chars:
					break
				i += step
			continue
		if size + len(para) + 2 > max_chars and buf:
			combined = "\n\n".join(buf)
			chunks.append({"filename": rel, "section": f"chunk:{section_idx}", "text": combined})
			section_idx += 1
			# start new buffer with overlap tail
			if overlap_chars > 0 and len(combined) > 0:
				tail = combined[-min(overlap_chars, max_chars - 1):]
				buf = [tail]
				size = len(tail)
			else:
				buf = []
				size = 0
		buf.append(para)
		size += len(para) + 2
	if buf:
		combined = "\n\n".join(buf)
		chunks.append({"filename": rel, "section": f"chunk:{section_idx}", "text": combined})
	return chunks


@mcp.tool()
def list_file_chunks(filename: str, source: str = "rechunk", include_text: bool = True, max_chars: int = 1500, overlap_chars: int = 200) -> list[dict]:
	"""列出某文件的所有分块。

	Args:
		filename: 可以是文件名（如 button.schema.json）或相对路径（references/button/index.md）。
		source: 'rechunk' 使用当前切分逻辑重新切分; 'index' 从 Chroma 已构建向量集合里读取。
		include_text: 是否返回文本内容（为 False 时只返回长度与标识）。
		max_chars: 当 source='rechunk' 时用于切分的最大 chunk 字符数。
		overlap_chars: 当 source='rechunk' 时相邻块的重叠字符数（默认 200）。
	Returns:
		list[ {id, filename, section, length, text?} ]
	"""
	# 寻找实际路径
	target_path: Path | None = None
	# 允许用户传入已经带子目录的路径
	candidates: list[Path] = []
	for base in [_SCHEMAS_DIR, _REFERENCES_DIR, _PROMPTS_DIR]:
		if not base.exists():
			continue
		# 直接匹配相对路径
		rel_candidate = (base / filename)
		if rel_candidate.exists() and rel_candidate.is_file():
			candidates.append(rel_candidate)
		# 遍历匹配文件名（不含路径）
		file_match = list(base.rglob(filename))
		candidates.extend([p for p in file_match if p.is_file()])
	if candidates:
		# 选择最短路径的匹配，避免多层目录重复
		target_path = sorted(candidates, key=lambda p: len(p.as_posix()))[0]
	if target_path is None:
		raise FileNotFoundError(f"文件未找到: {filename}")

	# 规范化相对名称
	if _is_relative_to(target_path, _SCHEMAS_DIR):
		rel_name = target_path.relative_to(_SCHEMAS_DIR).as_posix()
	elif _is_relative_to(target_path, _REFERENCES_DIR):
		rel_name = target_path.relative_to(_REFERENCES_DIR).as_posix()
	elif _is_relative_to(target_path, _PROMPTS_DIR):
		rel_name = target_path.relative_to(_PROMPTS_DIR).as_posix()
	else:
		rel_name = target_path.name

	results: list[dict] = []
	if source == "rechunk":
		for c in _file_to_chunks(target_path, max_chars=max_chars, overlap_chars=overlap_chars):
			entry = {
				"id": f"{c['filename']}::{c['section']}",
				"filename": c["filename"],
				"section": c["section"],
				"length": len(c["text"]),
			}
			if include_text:
				entry["text"] = c["text"]
			results.append(entry)
		return results
	elif source == "index":
		# 从 Chroma 集合读取（如果之前已 build）
		coll = _get_schema_collection(None)
		try:
			data = coll.get(where={"filename": rel_name})
		except Exception:
			return []
		ids = data.get("ids", [])
		docs = data.get("documents", [])
		metas = data.get("metadatas", [])
		for i, cid in enumerate(ids):
			meta = metas[i] if i < len(metas) else {}
			doc = docs[i] if i < len(docs) else ""
			entry = {
				"id": cid,
				"filename": meta.get("filename", rel_name),
				"section": meta.get("section", "unknown"),
				"length": len(doc),
			}
			if include_text:
				entry["text"] = doc
			results.append(entry)
		return results
	else:
		raise ValueError("source 只能是 'rechunk' 或 'index'")


# ---------- Resources: Schemas ----------
@mcp.resource("schema://list")
def list_schemas() -> str:
	"""List all available schema files (newline-separated)."""
	if not _SCHEMAS_DIR.exists():
		return ""  # empty list if directory missing
	files = [p.name for p in _iter_files(_SCHEMAS_DIR, suffixes=(".json", ".schema.json"))]
	files.sort()
	return "\n".join(files)


@mcp.resource("schema://stats")
def schema_stats() -> str:
	"""Basic stats about the schemas directory (as JSON string)."""
	total = 0
	count = 0
	for p in _iter_files(_SCHEMAS_DIR, suffixes=(".json", ".schema.json")):
		try:
			total += p.stat().st_size
			count += 1
		except OSError:
			pass
	payload = {"count": count, "total_bytes": total, "directory": str(_SCHEMAS_DIR)}
	return json.dumps(payload, ensure_ascii=False)


@mcp.resource("schema://{filename}")
def read_schema(filename: str) -> str:
	"""Read a schema file by name (e.g., button.schema.json)."""
	# Disallow path separators in filename to avoid nested traversals
	if "/" in filename or "\\" in filename:
		raise PermissionError("Invalid schema filename")
	# Ensure the extension
	if not (filename.endswith(".schema.json") or filename.endswith(".json")):
		filename = f"{filename}.schema.json"
	return _read_text_safe(_SCHEMAS_DIR, filename)


# ---------- Tools: Schemas ----------
@mcp.tool()
def list_schema_files(pattern: str | None = None) -> list[str]:
	"""List schema files (optionally filter by substring)."""
	if not _SCHEMAS_DIR.exists():
		return []
	out: List[str] = []
	for p in _iter_files(_SCHEMAS_DIR, suffixes=(".json", ".schema.json")):
		name = p.name
		if pattern and pattern not in name:
			continue
		out.append(name)
	out.sort()
	return out


@mcp.tool()
def read_schema_file(filename: str) -> dict:
	"""Read a schema file and return parsed JSON with metadata."""
	if "/" in filename or "\\" in filename:
		raise PermissionError("Invalid schema filename")
	if not (filename.endswith(".schema.json") or filename.endswith(".json")):
		filename = f"{filename}.schema.json"
	data = _load_json_safe(_SCHEMAS_DIR, filename)
	target = (_SCHEMAS_DIR / filename).resolve()
	st = target.stat()
	return {
		"schema": data,
		"metadata": {
			"size": st.st_size,
			"modified": st.st_mtime,
			"filename": target.name,
		},
	}


@mcp.tool()
def validate_json(schema_name: str, instance: dict[str, Any]) -> dict:
	"""Validate an instance against a named schema file.

	Args:
		schema_name: schema file name (auto .schema.json if missing)
		instance: JSON object to validate
	Returns:
		dict with valid: bool, errors: list[str]
	"""
	if "/" in schema_name or "\\" in schema_name:
		raise PermissionError("Invalid schema filename")
	if not (schema_name.endswith(".schema.json") or schema_name.endswith(".json")):
		schema_name = f"{schema_name}.schema.json"
	schema = _load_json_safe(_SCHEMAS_DIR, schema_name)
	validator = Draft202012Validator(schema)
	errors: List[str] = []
	for err in validator.iter_errors(instance):
		path = ".".join([str(p) for p in err.path]) or "<root>"
		errors.append(f"{path}: {err.message}")
	return {"valid": not errors, "errors": errors}


@mcp.tool()
def search_schemas(query: str, top_k: int = 5) -> list[dict]:
	"""Naive semantic-ish search over schema filenames and top-level keys.

	Strategy: simple scoring = occurrences of query tokens in filename + top-level keys.
	Returns list of {filename, score, keys} sorted by descending score.
	"""
	if not _SCHEMAS_DIR.exists():
		return []
	query_tokens = [t.lower() for t in query.split() if t.strip()]
	results: List[dict] = []
	for p in _iter_files(_SCHEMAS_DIR, suffixes=(".json", ".schema.json")):
		try:
			data = _load_json_safe(_SCHEMAS_DIR, p.name)
		except Exception:
			continue  # skip invalid JSON
		keys = list(data.keys()) if isinstance(data, dict) else []
		haystack = p.name.lower() + " " + " ".join([k.lower() for k in keys])
		score = sum(haystack.count(tok) for tok in query_tokens) if query_tokens else 0
		if score > 0:
			results.append({"filename": p.name, "score": score, "keys": keys})
	results.sort(key=lambda x: x["score"], reverse=True)
	return results[:top_k]


# ---------- ChromaDB-based Vector RAG over Schemas ----------
def _get_openai_embedding_function(model_name: str | None = None):
	# Support DashScope/OpenAI-compatible providers
	api_key = os.getenv("OPENAI_API_KEY") or os.getenv("DASHSCOPE_API_KEY")
	if not api_key:
		raise RuntimeError("OPENAI_API_KEY is not set in environment")
	model_name = model_name or _EMBED_MODEL_DEFAULT
	api_base = (
		os.getenv("OPENAI_BASE_URL")
		or os.getenv("OPENAI_API_BASE")
		or os.getenv("DASHSCOPE_BASE_URL")
	)
	# chromadb embedding_functions supports api_base kw in recent versions
	try:
		return embedding_functions.OpenAIEmbeddingFunction(
			api_key=api_key,
			model_name=model_name,
			api_base=api_base,
		)
	except TypeError:
		# Fallback if api_base not supported by installed chroma version
		return embedding_functions.OpenAIEmbeddingFunction(
			api_key=api_key,
			model_name=model_name,
		)


def _get_chroma_client() -> chromadb.PersistentClient:
	_CHROMA_PATH.mkdir(parents=True, exist_ok=True)
	return chromadb.PersistentClient(path=str(_CHROMA_PATH))


def _get_schema_collection(model_name: str | None = None):
	client = _get_chroma_client()
	ef = _get_openai_embedding_function(model_name)
	name = "ubml_schemas"
	return client.get_or_create_collection(name=name, embedding_function=ef)


# @mcp.tool()
def build_schema_vector_index(model: str | None = None, reset: bool = False, batch_size: int = 10, max_chars: int = 1500, overlap_chars: int = 200) -> dict:
	"""UBML: 构建通用文件向量索引（兼容旧名称）。

	将 schemas / references / prompts 下的文件进行通用段落切分并写入 Chroma。
	Args:
		model: 嵌入模型名
		reset: 是否清空已存在集合
		batch_size: 嵌入批量（<=10 以兼容部分服务）
		max_chars: 单 chunk 最大字符数
	Returns:
		{count, model, chroma_path}
	"""
	coll = _get_schema_collection(model)
	# Many OpenAI-compatible providers (e.g., DashScope) limit embeddings batch to 10
	try:
		eff_batch = max(1, int(batch_size))
	except Exception:
		eff_batch = 10
	eff_batch = min(eff_batch, 10)
	if reset:
		try:
			# Delete all existing items
			print("Resetting schema vector index...")
			coll.delete(where={})
		except Exception:
			pass
	ids: List[str] = []
	docs: List[str] = []
	metas: List[dict] = []
	count = 0
	def flush():
		nonlocal ids, docs, metas, count
		if ids:
			coll.upsert(ids=ids, documents=docs, metadatas=metas)
			count += len(ids)
			ids, docs, metas = [], [], []
	for file_path in _iter_rag_source_files():
		for c in _file_to_chunks(file_path, max_chars=max_chars, overlap_chars=overlap_chars):
			fid = f"{c['filename']}::{c['section']}"
			ids.append(fid)
			# 如果需要截断超长文本，可在此再做 safeguard
			txt = c["text"]
			if len(txt) > max_chars:
				txt = txt[:max_chars]
			docs.append(txt)
			metas.append({"filename": c["filename"], "section": c["section"]})
			if len(ids) >= eff_batch:
				flush()
	flush()
	return {"count": count, "model": model or _EMBED_MODEL_DEFAULT, "chroma_path": str(_CHROMA_PATH)}


# @mcp.tool()
def build_file_vector_index(model: str | None = None, reset: bool = False, batch_size: int = 10, max_chars: int = 1500, overlap_chars: int = 200) -> dict:
	"""UBML: 构建普通文件向量索引（功能同 build_schema_vector_index）。"""
	return build_schema_vector_index(model=model, reset=reset, batch_size=batch_size, max_chars=max_chars, overlap_chars=overlap_chars)


@mcp.tool()
def schema_vector_stats() -> dict:
	"""UBML: Return Chroma collection stats (count, path)."""
	coll = _get_schema_collection(None)
	try:
		cnt = coll.count()
	except Exception:
		cnt = 0
	return {"count": cnt, "chroma_path": str(_CHROMA_PATH)}


@mcp.tool()
def search_schema_vector(query: str, top_k: int = 5, model: str | None = None) -> list[dict]:
	"""UBML: 语义检索，在通用文件块中搜索。"""
	coll = _get_schema_collection(model)
	res = coll.query(query_texts=[query], n_results=max(1, top_k))
	items: List[dict] = []
	docs = res.get("documents") or [[]]
	metas = res.get("metadatas") or [[]]
	dists = res.get("distances") or [[]]
	for i in range(min(len(docs[0]), top_k)):
		meta = metas[0][i] if i < len(metas[0]) else {}
		dist = dists[0][i] if i < len(dists[0]) else None
		score = None
		if dist is not None:
			try:
				score = 1.0 - float(dist)
			except Exception:
				score = None
		items.append({
			"filename": meta.get("filename"),
			"section": meta.get("section"),
			"score": score,
			"snippet": (docs[0][i] or ""),
		})
	return items

@mcp.tool()
def search_file_vector(query: str, top_k: int = 5, model: str | None = None) -> list[dict]:
	"""新接口：普通文件向量检索。"""
	return search_schema_vector(query=query, top_k=top_k, model=model)

# @mcp.tool()
def purge_vector_index(delete_storage: bool = False) -> dict:
	"""删除当前 Chroma 向量集合；可选物理删除存储目录以完全重建。

	Args:
		delete_storage: True 时删除 `_CHROMA_PATH` 目录。
	Returns:
		{"status": str, "storage_removed": bool, "path": chroma路径}
	"""
	client = _get_chroma_client()
	try:
		client.delete_collection(name="ubml_schemas")
		status = "collection_deleted"
	except Exception:
		status = "collection_not_found"
	removed = False
	if delete_storage:
		try:
			import shutil
			shutil.rmtree(_CHROMA_PATH, ignore_errors=True)
			removed = True
			status += "_and_storage_removed"
		except Exception:
			status += "_storage_remove_failed"
	return {"status": status, "storage_removed": removed, "path": str(_CHROMA_PATH)}


# ---------- Tools: References (recursive paths) ----------
@mcp.tool()
def list_references(pattern: str | None = None) -> list[str]:
	"""List reference files (recursive). Optionally filter by filename substring pattern."""
	if not _REFERENCES_DIR.exists():
		return []
	paths: List[str] = []
	for p in _walk_files(_REFERENCES_DIR):
		rel = p.relative_to(_REFERENCES_DIR).as_posix()
		if pattern and pattern not in rel:
			continue
		paths.append(rel)
	paths.sort()
	return paths


@mcp.tool()
def read_reference(path: str) -> dict:
	"""Read a reference file by relative path from references directory.

	Args:
		path: POSIX-style relative path inside references (e.g., "button/index.md").
	Returns:
		dict with content and metadata.
	"""
	text = _read_text_safe(_REFERENCES_DIR, path)
	target = (_REFERENCES_DIR / path).resolve()
	st = target.stat()
	return {
		"content": text,
		"metadata": {
			"size": st.st_size,
			"modified": st.st_mtime,
			"path": target.relative_to(_REFERENCES_DIR).as_posix(),
		},
	}


# ---------- Optional prompt examples ----------
@mcp.prompt(title="List UBML Schemas")
def prompt_list_schemas() -> str:
	return (
		"List available UBML schemas by calling the resource 'schema://list'.\n"
		"Then read specific schema content using resource 'schema://{filename}'."
	)


# ---------- GraphRAG Tools ----------
if GRAPHRAG_AVAILABLE:
	
	@mcp.tool()
	def search_ubml_local(query: str, top_k: int = 5) -> str:
		"""使用向量检索搜索 UBML 组件文档（Local Search）
		
		Args:
			query: 查询问题，例如 "button 组件的 disabled 属性"
			top_k: 返回结果数量（默认 5）
			
		Returns:
			JSON 字符串，包含查询结果和状态信息
		"""
		# logger.info(f"search_ubml_local called with query='{query}', top_k={top_k}")
		# logger.debug("About to call run_graphrag_query")
		result = run_graphrag_query(query, method="local", top_k=top_k)
		# logger.debug(f"run_graphrag_query returned, success={result.get('success')}")
		output = json.dumps(result, ensure_ascii=False, indent=2)
		# logger.info(f"search_ubml_local returning {len(output)} chars")
		return output
	
	
	@mcp.tool()
	def search_ubml_global(query: str) -> str:
		"""使用知识图谱搜索 UBML 组件文档（Global Search）
		
		Args:
			query: 查询问题，例如 "UBML 的核心组件有哪些类别"
			
		Returns:
			JSON 字符串，包含查询结果和状态信息
		"""
		# logger.info(f"search_ubml_global called with query='{query}'")
		# logger.debug("About to call run_graphrag_query")
		result = run_graphrag_query(query, method="global")
		# logger.debug(f"run_graphrag_query returned, success={result.get('success')}")
		output = json.dumps(result, ensure_ascii=False, indent=2)
		# logger.info(f"search_ubml_global returning {len(output)} chars")
		return output
	
	
	@mcp.tool()
	def get_knowledge_base_status() -> str:
		"""获取 GraphRAG 知识库状态
		
		Returns:
			JSON 字符串，包含索引状态、统计信息等
		"""
		status = ensure_graphrag_initialized()
		stats = get_index_stats()
		result = {**status, **stats}
		return json.dumps(result, ensure_ascii=False, indent=2)
	
	
	@mcp.tool()
	def build_knowledge_base() -> str:
		"""构建或重建 GraphRAG 知识库索引
		
		注意：此操作可能需要 10-20 分钟
		
		Returns:
			JSON 字符串，包含构建结果
		"""
		result = build_graphrag_index()
		return json.dumps(result, ensure_ascii=False, indent=2)
	
	
	@mcp.resource("ubml://knowledge-base/status")
	def resource_kb_status() -> str:
		"""GraphRAG 知识库状态资源"""
		return get_knowledge_base_status()
	
	
	@mcp.prompt(title="Search UBML Components")
	def prompt_search_ubml() -> str:
		return (
			"Search UBML component documentation using GraphRAG:\n\n"
			"1. For specific questions about component properties:\n"
			"   Use search_ubml_local(query='your question')\n"
			"   Example: 'button 组件的 disabled 属性'\n\n"
			"2. For broad questions about component architecture:\n"
			"   Use search_ubml_global(query='your question')\n"
			"   Example: 'UBML 的核心组件有哪些类别'\n\n"
			"3. Check knowledge base status:\n"
			"   Use get_knowledge_base_status()"
		)


# ---------- Resources: Prompts directory access ----------
@mcp.resource("prompt://list")
def list_prompts() -> str:
	"""List prompt definition files (Markdown/text)."""
	if not _PROMPTS_DIR.exists():
		return ""
	files = [p.name for p in _iter_files(_PROMPTS_DIR, suffixes=(".md", ".txt", ".json"))]
	files.sort()
	return "\n".join(files)


@mcp.resource("prompt://stats")
def prompt_stats() -> str:
	"""Return simple stats (count + total bytes) for prompt files."""
	total = 0
	count = 0
	for p in _iter_files(_PROMPTS_DIR, suffixes=(".md", ".txt", ".json")):
		try:
			total += p.stat().st_size
			count += 1
		except OSError:
			pass
	return json.dumps({
		"count": count,
		"total_bytes": total,
		"directory": str(_PROMPTS_DIR)
	}, ensure_ascii=False)


@mcp.resource("prompt://{filename}")
def read_prompt(filename: str) -> str:
	"""Read a prompt file by name (auto-append .md if no extension)."""
	if "/" in filename or "\\" in filename:
		raise PermissionError("Invalid prompt filename")
	if not any(filename.endswith(ext) for ext in (".md", ".txt", ".json")):
		filename = f"{filename}.md"
	return _read_text_safe(_PROMPTS_DIR, filename)


# ---------- Run helper ----------
def run() -> None:  # entry point for script execution
	# Import here to avoid mandatory dependency at import time if not needed.
	mcp.run()


if __name__ == "__main__":
	mcp.run()


# Note: When using `uv run mcp dev src/nl2dsl_mas/ubml.py`, the MCP CLI will import this file
# and discover the `mcp` instance automatically.
