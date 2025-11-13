#!/usr/bin/env python
import sys
import warnings
from pathlib import Path

from crewai_utils.crew import CrewaiUtils
from crewai_utils import load_json_from_dir

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

def build_schema_inputs(root: str | Path = "schemas", reference_root: str | Path = "old_references",
                        props_root: str | Path = "props", output_dir: str | Path = "new_schemas") -> list[dict]:
    """读取指定目录下的 *.schema.json 列表并构建运行所需 inputs。

    每个元素包含：
    - topic: 从文件名中提取（去掉末尾 .schema 部分）
    - schema_path: 文件的相对路径（字符串）
    - schema: 解析后的 JSON 对象（供后续代理与任务使用）
    - reference_root: 引用文件根目录路径（仍保留，便于工具探索）
    - props_root: 属性文件根目录路径（仍保留，便于工具探索）
    - reference_content: 若存在 old_references/<topic>/index.md 则读取其文本内容；否则为空字符串
    - props_content: 若存在 props/<topic>.props.ts 则读取其文本内容；否则为空字符串
    - output_dir: 新 schema 输出目录
    """
    mapping = load_json_from_dir(root, pattern="*.schema.json", recursive=False, on_error="skip")

    def _read_text(path: Path) -> str:
        """尝试以 UTF-8 / UTF-8-SIG / GBK 顺序读取文本，失败返回空字符串。"""
        encodings = ["utf-8", "utf-8-sig", "gbk"]
        for enc in encodings:
            try:
                with path.open("r", encoding=enc) as f:
                    return f.read()
            except Exception:
                continue
        return ""
    inputs: list[dict] = []
    for rel, obj in mapping.items():
        stem = Path(rel).stem  # 例如 button-edit.schema
        topic = stem[:-7] if stem.endswith(".schema") else stem
        # 参考与 props 文件路径
        ref_path = Path(reference_root) / topic / "index.md"
        props_path = Path(props_root) / f"{topic}.props.ts"
        reference_content = _read_text(ref_path) if ref_path.is_file() else ""
        props_content = _read_text(props_path) if props_path.is_file() else ""
        inputs.append({
            "topic": topic,
            "schema_path": str(Path(root) / rel),
            "schema": obj,
            "reference_root": reference_root,
            "props_root": props_root,
            "reference_content": reference_content,
            "props_content": props_content,
            "output_dir": output_dir,
        })
    return inputs


def run():
    """Run the crew using schemas as inputs."""
    inputs = build_schema_inputs()
    # print(inputs[0])
    # return
    if not inputs:
        raise RuntimeError("未在 schemas 目录下找到任何 *.schema.json 文件。")
    try:
        for input_item in inputs:
            # 若输出文件已存在，则跳过本次处理
            schema_path = Path(input_item.get("schema_path", ""))
            out_dir = Path(input_item.get("output_dir", "new_schemas"))
            if schema_path.name:
                out_path = out_dir / schema_path.name
                if out_path.exists():
                    print(f"skip: {out_path} 已存在，跳过处理")
                    continue
            CrewaiUtils().crew().kickoff(inputs=input_item)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


