from crewai.tools import BaseTool
from typing import Type, Iterable, Optional, List
from pydantic import BaseModel, Field
from pathlib import Path
import json
from crewai_utils.utils import compare_json_keys
import shutil


class MyCustomToolInput(BaseModel):
    """Input schema for MyCustomTool."""
    argument: str = Field(..., description="Description of the argument.")

class MyCustomTool(BaseTool):
    name: str = "Name of my tool"
    description: str = (
        "Clear description for what this tool is useful for, your agent will need this information to use it."
    )
    args_schema: Type[BaseModel] = MyCustomToolInput

    def _run(self, argument: str) -> str:
        # Implementation goes here
        return "this is an example of a tool output, ignore it and move along."


class WriteSchemaFileInput(BaseModel):
    """输入参数：将 JSON 字符串写入输出目录，文件名通常与原 schema 保持一致。"""
    output_dir: str = Field(..., description="输出目录路径，将自动创建")
    filename: str = Field(..., description="输出文件名，例如 button-edit.schema.json")
    content: str = Field(..., description="要写入的 JSON 字符串，必须是合法 JSON")
    indent: int = Field(4, description="写入时的缩进空格数量")
    ensure_ascii: bool = Field(False, description="是否转义非 ASCII 字符，默认 False")


class WriteSchemaFileTool(BaseTool):
    name: str = "WriteSchemaFile"
    description: str = (
        "将新的 schema JSON 内容写入到指定输出目录，文件名与原 schema 一致或按指示提供。"
        "会校验 content 是否为合法 JSON 并进行规范化缩进。"
    )
    args_schema: Type[BaseModel] = WriteSchemaFileInput

    def _run(self, output_dir: str, filename: str, content: str, indent: int = 4, ensure_ascii: bool = False) -> str:
        # 校验 JSON
        try:
            data = json.loads(content)
        except Exception as e:
            return f"ERROR: content 不是合法 JSON: {e}"

        out_dir = Path(output_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / filename

        try:
            with out_path.open("w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=ensure_ascii, indent=indent)
                f.write("\n")
        except Exception as e:
            return f"ERROR: 写入文件失败: {e}"

        return f"OK: wrote {out_path.as_posix()}"


class CompareSchemaKeysInput(BaseModel):
    """输入参数：比较两个 schema 的键集合是否一致（仅比较键结构，忽略值）。"""
    original_path: str = Field(..., description="原始 schema.json 路径")
    processed_path: str = Field(..., description="写入后的新 schema.json 路径")


class CompareSchemaKeysTool(BaseTool):
    name: str = "CompareSchemaKeys"
    description: str = (
        "比较 original_path 与 processed_path 两个 JSON 的键结构是否一致，仅比较键路径集合，值可不同。"
        "默认会忽略所有 'description' 键（任何层级）。如有缺失或新增键，将返回详细列表。"
    )
    args_schema: Type[BaseModel] = CompareSchemaKeysInput

    def _run(self, original_path: str, processed_path: str) -> str:
        try:
            # 排除所有 description 键的比较
            ok, info = compare_json_keys(original_path, processed_path, ignore_key_names=("description",))
        except Exception as e:
            return f"ERROR: compare failed: {e}"

        if ok:
            return f"OK: keys matched. {info.get('summary','')}"
        details = []
        missing = info.get("missing") or []
        extra = info.get("extra") or []
        if missing:
            details.append("missing:" + ", ".join(missing[:20]) + (" ..." if len(missing) > 20 else ""))
        if extra:
            details.append("extra:" + ", ".join(extra[:20]) + (" ..." if len(extra) > 20 else ""))
        return "FAIL: keys differ. " + info.get("summary", "") + (" | " + " | ".join(details) if details else "")


# ---------------------------
# Custom directory & file tools
# ---------------------------

class DirectoryReadInput(BaseModel):
    """输入参数：列出目录下的文件。

    - directory: 目录路径
    - pattern: 匹配模式（glob），如 "*.props.ts"，默认 "*"
    - recursive: 是否递归
    - include_files / include_dirs: 控制是否包含文件/目录
    - max_results: 最多返回多少条，防止超长
    """
    directory: str = Field(..., description="要读取的目录路径")
    pattern: str = Field("*", description="glob 匹配模式，例如 *.props.ts")
    recursive: bool = Field(True, description="是否递归遍历子目录")
    include_files: bool = Field(True, description="返回文件")
    include_dirs: bool = Field(False, description="返回目录")
    max_results: int = Field(2000, description="返回的最大条目数")


class DirectoryReadTool(BaseTool):
    name: str = "DirectoryReadTool"
    description: str = (
        "列出某个目录下（可递归）的文件/目录列表。输出为以换行分隔的相对路径，统一为正斜杠。"
    )
    args_schema: Type[BaseModel] = DirectoryReadInput

    def _run(
        self,
        directory: str,
        pattern: str = "*",
        recursive: bool = True,
        include_files: bool = True,
        include_dirs: bool = False,
        max_results: int = 2000,
    ) -> str:
        root = Path(directory)
        if not root.exists() or not root.is_dir():
            return f"ERROR: 目录不存在: {root}"
        paths: List[Path] = []
        try:
            it = root.rglob(pattern) if recursive else root.glob(pattern)
            for p in it:
                if p.is_file() and include_files:
                    paths.append(p)
                elif p.is_dir() and include_dirs:
                    paths.append(p)
                if len(paths) >= max_results:
                    break
        except Exception as e:
            return f"ERROR: 遍历失败: {e}"

        # 统一为相对路径 + 正斜杠，避免奇怪的名称（如多余的点）
        rels = [p.relative_to(root).as_posix() for p in paths]
        return "\n".join(rels)


class FileReadInput(BaseModel):
    """输入参数：读取文本文件内容，带编码回退策略。"""
    path: str = Field(..., description="要读取的文件路径")
    encoding: Optional[str] = Field(None, description="优先使用的编码，默认自动回退")
    errors: str = Field("strict", description="解码错误策略：strict|ignore|replace")


class FileReadTool(BaseTool):
    name: str = "FileReadTool"
    description: str = (
        "读取文本文件，默认按 UTF-8 -> UTF-8-SIG -> GBK 回退解码，避免中文环境编码问题。"
    )
    args_schema: Type[BaseModel] = FileReadInput

    def _run(self, path: str, encoding: Optional[str] = None, errors: str = "strict") -> str:
        p = Path(path)
        if not p.exists() or not p.is_file():
            return f"ERROR: 文件不存在: {p}"

        tried: List[str] = []
        tried_errors: List[str] = []
        candidates = [encoding] if encoding else ["utf-8", "utf-8-sig", "gbk"]
        for enc in [e for e in candidates if e]:
            try:
                with p.open("r", encoding=enc, errors=errors) as f:
                    return f.read()
            except Exception as e:
                tried.append(enc)
                tried_errors.append(str(e))
                continue

        return "ERROR: 读取失败，已尝试编码：" + ", ".join(tried) + "; 最后错误：" + (tried_errors[-1] if tried_errors else "unknown")


# ---------------------------
# ReplaceInFileTool: 精准块替换（限制 new_schemas 下的文件）
# ---------------------------

class ReplaceInFileInput(BaseModel):
    """输入参数：基于 SEARCH/REPLACE 块替换文件内容。

    diff 格式示例（可多个块串联）：
    ------- SEARCH
    原始要匹配的整段文本（逐字符精确匹配）
    =======
    替换后的新文本（可为空表示删除）
    +++++++ REPLACE
    """
    path: str = Field(..., description="要修改的目标文件路径，必须位于 new_schemas 目录内")
    diff: str = Field(..., description="一个或多个 SEARCH/REPLACE 块")
    max_blocks: int = Field(200, description="安全上限，防止异常超大 diff")


class ReplaceInFileTool(BaseTool):
    name: str = "ReplaceInFile"
    description: str = (
        "按 SEARCH/REPLACE 块对文件进行局部精确替换：只能修改 new_schemas 下文件；"
        "每个块仅替换首个匹配。SEARCH 与文件内容需逐字符匹配（含空格、换行）。"
    )
    args_schema: Type[BaseModel] = ReplaceInFileInput

    _SEARCH_MARK = "------- SEARCH"
    _MID_MARK = "======="
    _REPLACE_MARK = "+++++++ REPLACE"

    def _parse_blocks(self, diff: str, max_blocks: int) -> List[tuple[str, str]]:
        lines = diff.splitlines()
        blocks: List[tuple[str, str]] = []
        i = 0
        while i < len(lines):
            if lines[i].strip() != self._SEARCH_MARK:
                i += 1
                continue
            i += 1
            search_buf: List[str] = []
            while i < len(lines) and lines[i].strip() != self._MID_MARK:
                search_buf.append(lines[i])
                i += 1
            if i >= len(lines):
                raise ValueError("块缺少 ======= 分隔符")
            i += 1  # skip MID
            replace_buf: List[str] = []
            while i < len(lines) and lines[i].strip() != self._REPLACE_MARK:
                replace_buf.append(lines[i])
                i += 1
            if i >= len(lines):
                raise ValueError("块缺少 +++++++ REPLACE 结束标记")
            i += 1  # skip REPLACE
            blocks.append(("\n".join(search_buf), "\n".join(replace_buf)))
            if len(blocks) > max_blocks:
                raise ValueError("块数量超过上限")
        if not blocks:
            raise ValueError("未解析到任何 SEARCH/REPLACE 块")
        return blocks

    def _run(self, path: str, diff: str, max_blocks: int = 200) -> str:
        p = Path(path)
        # 安全限制：必须在 new_schemas 目录内；若文件不存在则尝试从 schemas 目录复制同名文件
        try:
            if "new_schemas" not in p.parts:
                return "ERROR: 只允许修改 new_schemas 目录内的文件"
        except Exception:
            return "ERROR: 路径解析失败"

        if not p.exists():
            # 自动尝试复制原始 schema 文件
            try:
                parts = list(p.parts)
                idx = parts.index("new_schemas")
                project_root = Path(*parts[:idx]) if idx >= 0 else Path.cwd()
                source_candidate = project_root / "schemas" / p.name
                if source_candidate.exists():
                    p.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(source_candidate, p)
                else:
                    return f"ERROR: 目标文件不存在且找不到源文件: {source_candidate}"
            except Exception as e:
                return f"ERROR: 复制源文件失败: {e}"

        try:
            content = p.read_text(encoding="utf-8")
        except Exception as e:
            return f"ERROR: 读取目标文件失败: {e}"
        try:
            blocks = self._parse_blocks(diff, max_blocks)
        except Exception as e:
            return f"ERROR: diff 解析失败: {e}"

        modified = content
        applied = 0
        not_found: List[str] = []
        for search, replace in blocks:
            idx = modified.find(search)
            if idx == -1:
                not_found.append(search[:80] + ("..." if len(search) > 80 else ""))
                continue
            modified = modified.replace(search, replace, 1)
            applied += 1

        if applied:
            p.write_text(modified, encoding="utf-8")

        summary = [f"applied={applied}"]
        if not_found:
            summary.append(f"not_found_blocks={len(not_found)}")
        if not_found:
            summary.append("missing_samples=" + " | ".join(not_found[:3]))
        return "OK: " + ", ".join(summary)
