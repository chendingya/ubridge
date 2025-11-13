"""工具函数集合。

本模块提供用于比较两个 JSON（例如 schema.json 与其处理后的版本）键是否保持不变的函数。
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Iterable, Set, Tuple, Union, Dict, List, Iterator
import json


JsonLike = Union[dict, list, str, int, float, bool, None]
JsonInput = Union[str, Path, dict, list]


def _load_json(data: JsonInput) -> JsonLike:
	"""加载 JSON 数据。

	参数可以是：
	- 文件路径（str 或 Path）
	- 已解析的 dict 或 list
	返回解析后的 Python 对象。
	"""
	if isinstance(data, (dict, list)):
		return data
	if isinstance(data, (str, Path)):
		p = Path(data)
		if not p.exists():
			raise FileNotFoundError(f"JSON 文件不存在: {p}")
		with p.open("r", encoding="utf-8") as f:
			return json.load(f)
	raise TypeError("data 必须是文件路径 (str/Path) 或已解析的 dict/list")


def _collect_key_paths(obj: JsonLike, prefix: str = "") -> Set[str]:
	"""收集对象中所有“键路径”的集合，仅关注字典键，忽略值内容与数组下标。

	规则：
	- 字典中的每个键都记录为以点分割的路径，如 "a.b.c"。
	- 若值是列表，将遍历列表中的每个元素，但不把下标或数组标记写入路径；
	  例如 a=[{"b":1},{"b":2}] 会产生路径 {"a", "a.b"}。
	- 原始类型（str/int/float/bool/None）不再产生子路径。
	- 若根是列表，会遍历其元素并继续收集（尽管 schema 通常不是根为数组，也能兼容）。
	"""
	paths: Set[str] = set()

	if isinstance(obj, dict):
		for k, v in obj.items():
			current = f"{prefix}.{k}" if prefix else k
			paths.add(current)
			# 继续深入收集
			if isinstance(v, dict):
				paths |= _collect_key_paths(v, current)
			elif isinstance(v, list):
				for item in v:
					paths |= _collect_key_paths(item, current)
			# 基本类型则无需继续
	elif isinstance(obj, list):
		for item in obj:
			paths |= _collect_key_paths(item, prefix)

	return paths


def iter_json_paths(root: JsonInput, pattern: str = "*.json", recursive: bool = True) -> Iterator[Path]:
	"""遍历目录下的 JSON 文件路径。

	- root: 目录路径（str/Path）。若传入已解析对象，将抛出异常。
	- pattern: 文件匹配模式，默认 "*.json"；也可用 "*.schema.json" 等。
	- recursive: 是否递归遍历子目录，默认 True。
	返回 Path 迭代器。
	"""
	if isinstance(root, (dict, list)):
		raise TypeError("root 应为目录路径 (str/Path)，而不是已解析的 JSON 对象")
	root_path = Path(root)
	if not root_path.exists() or not root_path.is_dir():
		raise NotADirectoryError(f"目录不存在或不可用: {root_path}")

	if recursive:
		yield from root_path.rglob(pattern)
	else:
		yield from root_path.glob(pattern)


def load_json_from_dir(
	root: JsonInput,
	pattern: str = "*.json",
	recursive: bool = True,
	encoding: str = "utf-8",
	on_error: str = "raise",
) -> Dict[str, JsonLike]:
	"""加载目录下所有 JSON 文件。

	返回一个 dict：键为相对 root 的文件路径字符串，值为解析后的 JSON 对象。

	on_error:
	- "raise": 遇到解析错误时抛出异常（默认）。
	- "skip": 跳过解析失败的文件。
	- "none": 以 None 作为该文件的值返回。
	"""
	result: Dict[str, JsonLike] = {}

	if isinstance(root, (dict, list)):
		raise TypeError("root 应为目录路径 (str/Path)，而不是已解析的 JSON 对象")
	root_path = Path(root)
	if not root_path.exists() or not root_path.is_dir():
		raise NotADirectoryError(f"目录不存在或不可用: {root_path}")

	for p in iter_json_paths(root_path, pattern=pattern, recursive=recursive):
		rel = str(p.relative_to(root_path))
		try:
			with p.open("r", encoding=encoding) as f:
				result[rel] = json.load(f)
		except Exception as e:  # noqa: BLE001 - 提供灵活的错误策略
			if on_error == "raise":
				raise
			elif on_error == "skip":
				continue
			elif on_error == "none":
				result[rel] = None
			else:
				raise ValueError("on_error 仅支持 'raise'|'skip'|'none'") from e

        
	return result


def _filter_key_paths(paths: Set[str], ignore_key_names: Iterable[str] | None = None) -> Set[str]:
	"""根据要忽略的键名列表过滤键路径集合。

	- ignore_key_names: 需要忽略的“键名”（非完整路径）。若某路径的最后一段在该集合中，则过滤掉。
	例如：当 ignore_key_names 包含 "description" 时，会过滤掉所有以 ".description" 结尾或等于 "description" 的路径。
	"""
	if not ignore_key_names:
		return paths
	ignore = set(ignore_key_names)
	filtered: Set[str] = set()
	for p in paths:
		last = p.split(".")[-1]
		if last in ignore:
			continue
		filtered.add(p)
	return filtered


def compare_json_keys(
	original: JsonInput,
	processed: JsonInput,
	*,
	ignore_key_names: Iterable[str] | None = None,
) -> Tuple[bool, Dict[str, List[str]]]:
	"""比较两个 JSON 的键是否保持不变（值可以改变）。

	参数：
	- original: 原始 schema（文件路径或已解析对象）
	- processed: 处理后的 schema（文件路径或已解析对象）

	可选：
	- ignore_key_names: Iterable[str]，忽略这些“键名”（末级段），例如传入 ["description"] 可排除所有 description 键的比较。

	返回：
	- (ok, details)
	  - ok: bool，若两者的“键路径集合”完全一致，则为 True；否则 False。
	  - details: dict，包含三个字段：
		- missing: 在 processed 中缺失的键路径（原本有、后来没有）
		- extra: 在 processed 中额外出现的键路径（原本没有、后来新增）
		- summary: 简要统计信息字符串

	说明：
	- 仅比较字典键名的层级结构（以点号连接），不比较值内容；
	- 列表中的元素会被遍历，但不会把下标或数组标记纳入路径，从而只关心结构性键；
	- 若键名集合一致，则认为“键保持不变”。
	"""

	orig_obj = _load_json(original)
	proc_obj = _load_json(processed)

	orig_keys = _collect_key_paths(orig_obj)
	proc_keys = _collect_key_paths(proc_obj)

	# 应用忽略规则（例如忽略所有 description 键）
	orig_keys = _filter_key_paths(orig_keys, ignore_key_names)
	proc_keys = _filter_key_paths(proc_keys, ignore_key_names)

	missing = sorted(orig_keys - proc_keys)
	extra = sorted(proc_keys - orig_keys)

	ok = not missing and not extra
	details = {
		"missing": missing,
		"extra": extra,
		"summary": (
			f"original_keys={len(orig_keys)}, processed_keys={len(proc_keys)}, "
			f"missing={len(missing)}, extra={len(extra)}"
		),
	}
	return ok, details


__all__ = [
	"compare_json_keys",
	"iter_json_paths",
	"load_json_from_dir",
]


if __name__ == "__main__":
	# 简单命令行用法：
	# 1) 比较键结构：python utils.py original.json processed.json
	# 2) 列出目录 JSON：python utils.py list d:\\path\\to\\schemas
	import sys

	def _print_compare_help() -> None:
		print("用法: python utils.py <original_schema.json> <processed_schema.json>")

	def _print_list_help() -> None:
		print("用法: python utils.py list <dir> [pattern=*.json] [--no-recursive]")

	if len(sys.argv) == 1:
		_print_compare_help()
		print()
		_print_list_help()
		raise SystemExit(1)

	if sys.argv[1] == "list":
		if len(sys.argv) < 3:
			_print_list_help()
			raise SystemExit(1)
		root = sys.argv[2]
		pattern = "*.json"
		recursive = True
		if len(sys.argv) >= 4 and not sys.argv[3].startswith("--"):
			pattern = sys.argv[3]
		if any(arg == "--no-recursive" for arg in sys.argv[3:]):
			recursive = False

		for p in iter_json_paths(root, pattern=pattern, recursive=recursive):
			print(p)
		raise SystemExit(0)

	if len(sys.argv) != 3:
		_print_compare_help()
		raise SystemExit(1)

	ok, info = compare_json_keys(sys.argv[1], sys.argv[2])
	if ok:
		print("键保持不变 ✅")
	else:
		print("键已发生变化 ❌")
		if info["missing"]:
			print("缺失的键:")
			for k in info["missing"]:
				print("  -", k)
		if info["extra"]:
			print("新增的键:")
			for k in info["extra"]:
				print("  -", k)
		print(info["summary"])

