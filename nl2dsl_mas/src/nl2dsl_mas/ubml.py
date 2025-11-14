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

from mcp.server.fastmcp import FastMCP
import logging

# Configure verbose logging to help debugging MCP/GraphRAG calls
logging.basicConfig(
	level=logging.DEBUG,
	format='[%(asctime)s] %(levelname)s %(name)s: %(message)s',
)
logger = logging.getLogger(__name__)
logger.debug('UBML MCP server module imported')

# 加载环境变量（确保 DASHSCOPE_API_KEY 等可用）
try:
	from dotenv import load_dotenv
	# 从项目根目录加载 .env
	_project_root = Path(__file__).resolve().parents[2]
	_env_file = _project_root / ".env"
	if _env_file.exists():
		load_dotenv(_env_file)
except ImportError:
	pass  # dotenv 不是必需的，环境变量可能已经设置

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
		logger.info(f"search_ubml_local called with query='{query}', top_k={top_k}")
		logger.debug("About to call run_graphrag_query")
		result = run_graphrag_query(query, method="local", top_k=top_k)
		logger.debug(f"run_graphrag_query returned, success={result.get('success')}")
		output = json.dumps(result, ensure_ascii=False, indent=2)
		logger.info(f"search_ubml_local returning {len(output)} chars")
		return output
	
	
	@mcp.tool()
	def search_ubml_global(query: str) -> str:
		"""使用知识图谱搜索 UBML 组件文档（Global Search）
		
		Args:
			query: 查询问题，例如 "UBML 的核心组件有哪些类别"
			
		Returns:
			JSON 字符串，包含查询结果和状态信息
		"""
		logger.info(f"search_ubml_global called with query='{query}'")
		logger.debug("About to call run_graphrag_query")
		result = run_graphrag_query(query, method="global")
		logger.debug(f"run_graphrag_query returned, success={result.get('success')}")
		output = json.dumps(result, ensure_ascii=False, indent=2)
		logger.info(f"search_ubml_global returning {len(output)} chars")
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
