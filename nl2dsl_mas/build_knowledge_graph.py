#!/usr/bin/env python3
"""构建基于 GraphRAG 的 UBML 知识库."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path
from typing import Any, Dict, Iterable, List, Tuple

from dotenv import load_dotenv


def _format_enum(values: Iterable[Any]) -> str:
    return ", ".join(json.dumps(v, ensure_ascii=False) for v in values)


def _format_property(name: str, data: Dict[str, Any], required: bool) -> str:
    prop_type = data.get("type", "(any)")
    description = data.get("description", "") or "无描述"
    default = data.get("default")
    enum = data.get("enum")
    ref = data.get("$ref")
    items = data.get("items")

    lines = [f"### {name}"]
    lines.append(f"- 类型: `{prop_type}`")
    lines.append(f"- 是否必填: {'是' if required else '否'}")
    lines.append(f"- 描述: {description}")

    if default is not None:
        lines.append(f"- 默认值: `{json.dumps(default, ensure_ascii=False)}`")
    if enum:
        lines.append(f"- 枚举取值: {_format_enum(enum)}")
    if ref:
        lines.append(f"- 引用: `{ref}`")
    if items:
        item_desc = items.get("description") if isinstance(items, dict) else None
        item_type = items.get("type") if isinstance(items, dict) else None
        lines.append("- 数组元素:")
        if item_type:
            lines.append(f"  - 类型: `{item_type}`")
        if item_desc:
            lines.append(f"  - 描述: {item_desc}")
        if isinstance(items, dict) and "$ref" in items:
            lines.append(f"  - 引用: `{items['$ref']}`")

    return "\n".join(lines)


def _collect_definitions(schema: Dict[str, Any]) -> List[Tuple[str, Dict[str, Any]]]:
    defs = []
    for key in ("definitions", "$defs"):
        mapping = schema.get(key)
        if isinstance(mapping, dict):
            for name, definition in mapping.items():
                defs.append((name, definition))
    return defs


def schema_to_markdown(component_type: str, schema_data: Dict[str, Any]) -> str:
    title = schema_data.get("title", component_type)
    description = schema_data.get("description", "无描述")
    required_fields = set(schema_data.get("required", []))
    props = schema_data.get("properties", {})

    lines: List[str] = [f"# 组件：{title} ({component_type})", ""]
    
    # 添加元信息部分
    lines.append("## 元信息")
    lines.append(f"- **Schema ID**: {schema_data.get('$id', 'N/A')}")
    lines.append(f"- **Schema 版本**: {schema_data.get('$schema', 'N/A')}")
    lines.append("")
    
    lines.append("## 概述")
    lines.append(description or "无描述")
    lines.append("")

    if required_fields:
        lines.append("## 必需字段")
        for field in sorted(required_fields):
            lines.append(f"- `{field}`")
        lines.append("")

    if props:
        lines.append("## 属性说明")
        for name, data in props.items():
            lines.append(_format_property(name, data, name in required_fields))
            lines.append("")

    definitions = _collect_definitions(schema_data)
    if definitions:
        lines.append("## 内部定义 ($defs)")
        for name, definition in definitions:
            def_desc = definition.get("description", "无描述")
            lines.append(f"### {name}")
            lines.append(def_desc)
            sub_props = definition.get("properties", {})
            if sub_props:
                lines.append("- 子属性：")
                for sub_name, sub_data in sub_props.items():
                    sub_type = sub_data.get("type", "(any)")
                    lines.append(f"  - `{sub_name}`: {sub_type}")
            lines.append("")

    pattern_props = schema_data.get("patternProperties")
    if pattern_props:
        lines.append("## 正则属性约束")
        for pattern, data in pattern_props.items():
            lines.append(f"- 模式 `{pattern}`: {data.get('description', '')}")
        lines.append("")

    # 添加忽略字段信息
    ignore_fields = schema_data.get("ignore")
    if ignore_fields:
        lines.append("## 忽略字段")
        lines.append("以下字段在某些场景下应该被忽略：")
        for field in ignore_fields:
            lines.append(f"- `{field}`")
        lines.append("")

    # 添加事件信息
    events = schema_data.get("events")
    if events:
        lines.append("## 支持事件")
        lines.append("该组件支持以下事件：")
        for event_name, event_desc in events.items():
            lines.append(f"- **{event_name}**: {event_desc}")
        lines.append("")

    if schema_data.get("allOf"):
        lines.append("## allOf 约束")
        lines.append(json.dumps(schema_data["allOf"], indent=2, ensure_ascii=False))
        lines.append("")

    if schema_data.get("anyOf"):
        lines.append("## anyOf 约束")
        lines.append(json.dumps(schema_data["anyOf"], indent=2, ensure_ascii=False))
        lines.append("")

    if schema_data.get("oneOf"):
        lines.append("## oneOf 约束")
        lines.append(json.dumps(schema_data["oneOf"], indent=2, ensure_ascii=False))
        lines.append("")

    if schema_data.get("examples"):
        lines.append("## 官方示例")
        lines.append(json.dumps(schema_data["examples"], indent=2, ensure_ascii=False))
        lines.append("")

    return "\n".join(lines).strip() + "\n"


def collect_ubml_samples(schemas_dir: Path, output_dir: Path) -> List[Dict[str, Any]]:
    output_dir.mkdir(parents=True, exist_ok=True)
    samples: List[Dict[str, Any]] = []

    schema_files = sorted(schemas_dir.glob("*.schema.json"))
    total = len(schema_files)
    
    for idx, schema_file in enumerate(schema_files, 1):
        try:
            schema_data = json.loads(schema_file.read_text(encoding="utf-8"))
            component_type = schema_file.stem.replace(".schema", "")
            markdown = schema_to_markdown(component_type, schema_data)

            output_file = output_dir / f"{component_type}.md"
            output_file.write_text(markdown, encoding="utf-8")

            samples.append(
                {
                    "kind": "schema",
                    "component": component_type,
                    "title": schema_data.get("title", component_type),
                    "source": str(Path("schemas") / schema_file.relative_to(schemas_dir)),
                    "document": str(output_file.relative_to(output_dir.parent)),
                }
            )
            print(f"  [{idx}/{total}] ✓ Processed: {component_type}")
        except Exception as exc:  # pragma: no cover - 记录异常
            print(f"  [{idx}/{total}] ✗ Error processing {schema_file.name}: {exc}")

    print(f"\n✓ Total components documented: {len(samples)}")
    print(f"✓ Documentation output: {output_dir}")
    return samples


def collect_reference_docs(references_dir: Path, output_dir: Path) -> List[Dict[str, Any]]:
    if not references_dir.exists():
        print(f"⚠️  References directory not found: {references_dir}")
        return []

    output_dir.mkdir(parents=True, exist_ok=True)
    records: List[Dict[str, Any]] = []

    md_files = sorted(references_dir.rglob("*.md"))
    total = len(md_files)
    
    for idx, md_file in enumerate(md_files, 1):
        try:
            rel_path = md_file.relative_to(references_dir)
            content = md_file.read_text(encoding="utf-8")

            header = (
                f"<!-- Source: references/{rel_path.as_posix()} -->\n\n"
                f"# 参考文档：{rel_path.stem}\n\n"
            )

            # 保留原目录信息，使用下划线避免路径冲突
            safe_name = "reference__" + rel_path.as_posix().replace("/", "__").replace(".md", "")
            output_file = output_dir / f"{safe_name}.md"
            output_file.write_text(header + content, encoding="utf-8")

            records.append(
                {
                    "kind": "reference",
                    "title": rel_path.stem,
                    "source": str(Path("references") / rel_path),
                    "document": str(output_file.relative_to(output_dir.parent)),
                }
            )
            print(f"  [{idx}/{total}] ✓ Added: {rel_path}")
        except Exception as exc:  # pragma: no cover
            print(f"  [{idx}/{total}] ✗ Error processing {md_file}: {exc}")

    print(f"\n✓ Total reference documents: {len(records)}")
    return records


def ensure_graphrag_project(root_dir: Path) -> None:
    root_dir.mkdir(parents=True, exist_ok=True)

    settings_file = root_dir / "settings.yaml"
    if settings_file.exists():
        return

    print("Initializing GraphRAG project (first run)...")
    result = subprocess.run(
        ["graphrag", "init", "--root", str(root_dir)],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        raise RuntimeError(
            "Failed to initialize GraphRAG project:\n" + result.stderr.strip()
        )


def build_graphrag_index(root_dir: Path) -> None:
    print("\n=== Building GraphRAG Index ===")
    print("This may take 10-20 minutes depending on document count...")
    print()

    # 清理上次输出，避免旧结果干扰
    output_dir = root_dir / "output"
    if output_dir.exists():
        print("  🧹 Cleaning previous output...")
        for path in output_dir.iterdir():
            if path.is_file():
                path.unlink()
        print("  ✓ Previous output cleaned")

    print("\n  📊 Starting GraphRAG indexing pipeline...")
    print("  ⏳ This will perform the following steps:")
    print("     1. Loading input documents")
    print("     2. Creating text chunks")
    print("     3. Extracting entities and relationships (using qwen-max)")
    print("     4. Building knowledge graph")
    print("     5. Generating embeddings (using text-embedding-v4)")
    print("     6. Creating community reports")
    print("\n  Please wait...\n")

    result = subprocess.run(
        ["graphrag", "index", "--root", str(root_dir), "--verbose"],
        capture_output=False,  # 直接显示输出
        text=True,
    )

    print("\n")
    if result.returncode != 0:
        raise RuntimeError("GraphRAG indexing failed. Check logs above for details.")

    print("✅ GraphRAG index built successfully!")
    print(f"\n📁 Output location: {output_dir}")
    print(f"\n💡 You can now query with:")
    print(f"   graphrag query --root {root_dir} --method local --query '你的问题'")


def main() -> None:
    print("=" * 70)
    print("  UBML Knowledge Graph Builder with 百炼 (DashScope)")
    print("=" * 70)
    print()

    project_root = Path(__file__).parent
    schemas_dir = project_root / "schemas"

    default_graphrag_root = project_root / "src" / "nl2dsl_mas" / "ubml_graphrag"
    legacy_graphrag_root = project_root / "ubml_graphrag"

    graphrag_root = default_graphrag_root
    if not default_graphrag_root.exists() and legacy_graphrag_root.exists():
        print("⚠️  检测到旧版 GraphRAG 目录 ubml_graphrag/，暂时继续使用该路径。")
        print("   建议将内容迁移至 src/nl2dsl_mas/ubml_graphrag/ 并删除旧目录以保持一致性。\n")
        graphrag_root = legacy_graphrag_root

    docs_dir = graphrag_root / "input"

    if not schemas_dir.exists():
        raise FileNotFoundError(f"Schemas directory not found: {schemas_dir}")

    print("🧹 Cleaning previous input documents...")
    if docs_dir.exists():
        shutil.rmtree(docs_dir)
    print("✓ Cleaned\n")

    # 加载环境变量 - 优先从 GraphRAG 项目目录中的 .env 加载百炼配置
    print("🔑 Loading configuration...")
    graphrag_env = graphrag_root / ".env"
    if graphrag_env.exists():
        load_dotenv(dotenv_path=graphrag_env, override=True)
        print(f"✓ Loaded from {graphrag_env}")
    else:
        load_dotenv(dotenv_path=project_root / ".env", override=False)
        print(f"✓ Loaded from {project_root / '.env'}")

    # 验证百炼 API Key
    if "DASHSCOPE_API_KEY" not in os.environ or os.environ["DASHSCOPE_API_KEY"] == "<YOUR_DASHSCOPE_API_KEY>":
        raise EnvironmentError(
            "\n❌ 错误: 请在 src/nl2dsl_mas/ubml_graphrag/.env 中配置 DASHSCOPE_API_KEY（阿里云百炼 API Key）。"
            "\n   如果仍在使用旧路径，请在 ubml_graphrag/.env 中进行配置。"
        )
    print(f"✓ API Key configured: {os.environ['DASHSCOPE_API_KEY'][:10]}...\n")

    print("=" * 70)
    print("📄 Step 1: Converting JSON Schema files to documentation")
    print("=" * 70)
    schema_records = collect_ubml_samples(schemas_dir, docs_dir)

    print("\n" + "=" * 70)
    print("📚 Step 1.5: Importing reference markdown documents")
    print("=" * 70)
    reference_records = collect_reference_docs(project_root / "references", docs_dir)

    print("\n💾 Saving metadata...")
    metadata = schema_records + reference_records
    meta_file = graphrag_root / "metadata.json"
    meta_file.write_text(
        json.dumps(metadata, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    print(f"✓ Metadata saved to {meta_file}")

    print("\n" + "=" * 70)
    print("⚙️  Step 2: Preparing GraphRAG project")
    print("=" * 70)
    ensure_graphrag_project(graphrag_root)
    print("✓ GraphRAG project ready\n")

    print("=" * 70)
    print("🚀 Step 3: Building GraphRAG index with 百炼 (DashScope)")
    print("=" * 70)
    print("  📊 Configuration:")
    print("     • Embedding Model: text-embedding-v4 (1536 dimensions)")
    print("     • LLM Model: qwen-max")
    print("     • Input Documents: {} total".format(len(metadata)))
    build_graphrag_index(graphrag_root)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # pragma: no cover - 统一错误提示
        print(f"\n✗ Failed to build knowledge graph: {exc}")
