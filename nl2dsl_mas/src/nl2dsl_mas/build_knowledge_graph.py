#!/usr/bin/env python3
"""构建基于 GraphRAG 的 UBML 知识库."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path
from typing import Any, Dict, Iterable, List, Tuple, Optional

from dotenv import load_dotenv

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None  # type: ignore


def _get_openai_client() -> Optional[Any]:
    """获取 OpenAI 客户端，用于调用百炼 API."""
    if OpenAI is None:
        print("  ⚠️  OpenAI module not available")
        return None
    
    api_key = os.environ.get("DASHSCOPE_API_KEY")
    api_base = os.environ.get("OPENAI_API_BASE", "https://dashscope.aliyuncs.com/compatible-mode/v1")
    
    if not api_key:
        print("  ⚠️  DASHSCOPE_API_KEY not found in environment")
        return None
    
    print(f"  ✅ Creating OpenAI client with API base: {api_base}")
    return OpenAI(api_key=api_key, base_url=api_base)


def _call_llm_for_fusion(schema_content: str, reference_content: str, component_name: str, has_reference: bool = True) -> str:
    """
    使用大模型融合 Schema 和 Reference 内容，生成优化的文档。
    
    Args:
        schema_content: Schema 的 JSON 内容
        reference_content: Reference 的 Markdown 内容 (可能为空)
        component_name: 组件名称
        has_reference: 是否有 Reference 文档
    
    Returns:
        融合后的 Markdown 文档
    """
    client = _get_openai_client()
    if client is None:
        # 如果无法获取客户端,使用模板方案
        print(f"  ⚠️  OpenAI client not available, using fallback")
        return _template_based_fusion(schema_content, reference_content, component_name)
    
    model = os.environ.get("OPENAI_MODEL", "qwen-max")
    
    # 根据是否有 Reference 选择不同的提示词
    if has_reference:
        system_prompt = """你是一个技术文档整合专家，负责将 JSON Schema 和参考文档融合成适合 RAG 检索的文档。

🎯 核心任务：
将 UBML 组件的 Schema 定义和 Reference 文档**如实整合**，不添加、不编造任何原文档中不存在的信息。

📋 核心原则：
1. **忠实原文**：只整合已有信息，绝不编造示例代码或配置
2. **RAG 优化**：使用列表段落格式（非表格），便于向量检索
3. **语义独立**：每个属性单独成段，包含完整上下文
4. **简洁精准**：避免冗余，每个知识点只表达一次
5. **按需输出**：只输出有实际内容的章节

📐 推荐文档结构（灵活调整）：

# {组件中文名} ({英文ID})

{一句话概述组件用途}

## 属性说明

{每个属性独立成段，格式如下：}

**{属性名}** (`{类型}`)
- 默认值：`{默认值}` / 必填 / 无
- 说明：{Schema 中的 description，如果为空或"无描述"，从 Reference 中补充}
- {如果有枚举值}可选值：`value1` | `value2` | `value3`
- {如果有特殊说明}注意：{补充说明}

{如果属性有分组（如 appearance 对象），使用小标题：}
### 外观配置 (appearance)

**class** (`string`)
- 说明：自定义 CSS 类名

**style** (`string`)
- 说明：内联样式字符串

## 使用场景 [仅当 Reference 中有明确章节标题时输出]

{如果 Reference 有场景章节（如"基本用法"、"禁用"、"尺寸"等），列举标题和对应的 demo 文件}
{格式：}

**{章节标题}**  
演示文件：`{demos/xxx/yyy.vue}`

{不要添加额外解释或代码，只列出 Reference 中已有的信息}

## 示例与演示 [仅当 Schema 中有 examples 时输出]

{如果 Schema.examples 存在，直接引用其 JSON 内容}
{如果 Reference 中提到了 demo 文件，列举出来：}

Reference 文档提供了以下演示文件：
- `{demos/xxx/basic.vue}` - 基本用法
- `{demos/xxx/disable.vue}` - 禁用状态
...

{绝不编造 JSON 配置示例！}

## 事件 [仅当 Schema 或 Reference 中明确定义了事件时输出]

**{事件名}**
- 触发时机：{具体说明}
- 参数：{参数说明}

## 重要提示 [仅当存在以下情况时输出]

- ⚠️ **类型不一致**：Schema 定义为 X，但 Reference 说明为 Y
- 🚫 **废弃属性**：{属性名} 已废弃，建议使用 {新属性名}
- 📝 **命名差异**：Schema 使用 {名称1}，常见用法为 {名称2}
- 🔒 **使用限制**：{具体限制说明}

---

**技术规范**
- Schema ID: {$id}
- 必填字段: {required 数组} / 无
- 组件类型: {type 的默认值}

🚫 严格禁止：
❌ 绝不编造 JSON/Vue/React 代码示例（Schema.examples 除外）
❌ 绝不使用 Markdown 表格（必须用段落 + 列表格式）
❌ 绝不添加推断性说明（如"可能需要..."、"建议通过...实现"）
❌ 绝不输出 Schema 和 Reference 中都没有的属性、配置或用法
❌ 绝不输出空洞章节（如"暂无示例"、"插槽：暂无支持"）
❌ 避免过度使用分隔线 `---`（仅在大章节间使用）

✅ 必须做到：
✅ 每个属性单独成段：包含属性名、类型、默认值、说明
✅ 如实标注 Schema 与 Reference 的不一致（类型、命名等）
✅ 仅列出已有的 demo 文件名，不解释其用法
✅ 如果 Schema.description 为空，尝试从 Reference 中找对应说明
✅ 如果找不到说明，写"说明：（Schema 中无描述）"
✅ 控制篇幅：简单组件 ≤ 80 行，复杂组件 ≤ 120 行
✅ 保持语义独立性，每段可单独被 RAG 检索并理解
"""
    else:
        # 只有 Schema 没有 Reference 的提示词
        system_prompt = """你是一个技术文档转换专家，负责将 JSON Schema 转换为适合 RAG 检索的文档格式。

🎯 核心任务：
将 UBML 组件的 Schema 定义转换为清晰、结构化、RAG 友好的技术文档。

📋 核心原则：
1. **忠实原文**：只使用 Schema 中已有的信息，不编造
2. **RAG 优化**：使用列表段落格式（非表格），便于向量检索
3. **语义独立**：每个属性单独成段，包含完整上下文
4. **简洁精准**：避免冗余，每个知识点只表达一次

📐 文档结构：

# {组件中文名} ({英文ID})

{从 Schema.description 提取概述，如果为空则写"组件类型: {type}"}

## 属性说明

{每个属性独立成段：}

**{属性名}** (`{类型}`)
- 默认值：`{默认值}` / 必填 / 无
- 说明：{Schema.description，如为空则写"(Schema 中无描述)"}
- {如果有枚举}可选值：`value1` | `value2` | `value3`

### 外观配置 (appearance)
{如果有 appearance 对象，展开其子属性}

## 技术规范
- Schema ID: {$id}
- 必填字段: {required 数组} / 无
- 组件类型: {type 的默认值}
- {如果有 ignore 字段}忽略字段: {列举}
- {如果有 events}支持事件: {列举}

🚫 严格禁止：
❌ 绝不编造任何 Schema 中不存在的信息
❌ 绝不使用 Markdown 表格
❌ 绝不输出空洞章节

✅ 必须做到：
✅ 每个属性单独成段，格式统一
✅ 如果 description 为空，标注"(Schema 中无描述)"
✅ 控制篇幅 ≤ 60 行
✅ 保持语义独立性
"""

    if has_reference:
        user_prompt = f"""请融合以下内容，生成 {component_name} 组件的完整技术文档：

## Schema 定义（JSON Schema）
```json
{schema_content}
```

## 参考文档（Markdown）
```markdown
{reference_content}
```

请生成融合后的完整文档。"""
    else:
        user_prompt = f"""请将以下 Schema 转换为 RAG 友好的技术文档：

## Schema 定义（JSON Schema）
```json
{schema_content}
```

请生成转换后的完整文档。"""

    try:
        print(f"  🤖 Calling LLM for {component_name}...")
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.3,
            max_tokens=8000,
        )
        
        result = response.choices[0].message.content or ""
        if result:
            print(f"  ✅ LLM returned {len(result)} bytes")
        return result
    
    except Exception as e:
        print(f"  ⚠️  LLM fusion failed for {component_name}: {e}")
        print(f"  ℹ️  Falling back to template-based fusion")
        import traceback
        traceback.print_exc()
        # 失败时使用模板融合
        return _template_based_fusion(schema_content, reference_content, component_name)


def _template_based_fusion(schema_content: str, reference_content: str, component_name: str) -> str:
    """模板基础的融合方案（作为 LLM 失败时的后备方案）."""
    schema_data = json.loads(schema_content)
    
    lines = [
        f"# 组件：{component_name}",
        "",
        "## 📋 组件概述",
        schema_data.get("description", "无描述"),
        "",
        "## 📦 Schema 技术规范",
        "",
        "### 元信息",
        f"- **Schema ID**: {schema_data.get('$id', 'N/A')}",
        f"- **Schema 版本**: {schema_data.get('$schema', 'N/A')}",
        "",
        "### 必需字段",
    ]
    
    required = schema_data.get("required", [])
    if required:
        for field in required:
            lines.append(f"- `{field}`")
    else:
        lines.append("无必需字段")
    
    lines.extend([
        "",
        "### 属性说明",
        "",
    ])
    
    props = schema_data.get("properties", {})
    for name, prop in props.items():
        prop_type = prop.get("type", "any")
        description = prop.get("description", "无描述")
        default = prop.get("default")
        enum = prop.get("enum")
        
        lines.append(f"#### {name}")
        lines.append(f"- **类型**: `{prop_type}`")
        lines.append(f"- **必填**: {'是' if name in required else '否'}")
        lines.append(f"- **描述**: {description}")
        if default is not None:
            lines.append(f"- **默认值**: `{json.dumps(default, ensure_ascii=False)}`")
        if enum:
            lines.append(f"- **可选值**: {', '.join(f'`{v}`' for v in enum)}")
        lines.append("")
    
    lines.extend([
        "",
        "## 📚 使用文档",
        "",
        reference_content,
    ])
    
    return "\n".join(lines)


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


def collect_ubml_samples(
    schemas_dir: Path, 
    references_dir: Path,
    output_dir: Path,
    use_llm_fusion: bool = True
) -> List[Dict[str, Any]]:
    """
    收集并融合 UBML 组件文档。
    
    Args:
        schemas_dir: Schema 文件目录
        references_dir: Reference 文档目录
        output_dir: 输出目录
        use_llm_fusion: 是否使用 LLM 进行融合（默认 True）
    
    Returns:
        组件记录列表
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    samples: List[Dict[str, Any]] = []

    schema_files = sorted(schemas_dir.glob("*.schema.json"))
    total = len(schema_files)
    
    print(f"  📊 Processing mode: {'LLM-based fusion' if use_llm_fusion else 'Template-based fusion'}")
    print(f"  📁 Total schema files: {total}")
    print()
    
    for idx, schema_file in enumerate(schema_files, 1):
        try:
            # 1. 读取 Schema
            schema_content = schema_file.read_text(encoding="utf-8")
            schema_data = json.loads(schema_content)
            component_type = schema_file.stem.replace(".schema", "")
            
            # 2. 查找对应的 Reference 文档
            # 命名规范：组件 A 的 reference 在 references/A/index.md
            reference_file = references_dir / component_type / "index.md"
            reference_content = ""
            
            if reference_file.exists():
                reference_content = reference_file.read_text(encoding="utf-8")
                print(f"  [{idx}/{total}] 📖 Found reference: {component_type}/index.md")
            else:
                print(f"  [{idx}/{total}] ⚠️  No reference found for {component_type}, using schema only")
            
            # 3. 融合生成文档 - 始终尝试使用 LLM
            has_ref = bool(reference_content)
            if use_llm_fusion and OpenAI is not None:
                if has_ref:
                    print(f"  [{idx}/{total}] 🤖 Using LLM to fuse Schema + Reference: {component_type}")
                else:
                    print(f"  [{idx}/{total}] 🤖 Using LLM to convert Schema: {component_type}")
                markdown = _call_llm_for_fusion(schema_content, reference_content, component_type, has_reference=has_ref)
            elif reference_content:
                print(f"  [{idx}/{total}] 📝 Using template fusion: {component_type}")
                markdown = _template_based_fusion(schema_content, reference_content, component_type)
            else:
                # LLM 不可用且无 Reference，使用原有方法
                print(f"  [{idx}/{total}] 📋 Schema only (template): {component_type}")
                markdown = schema_to_markdown(component_type, schema_data)

            # 4. 写入输出文件
            output_file = output_dir / f"{component_type}.md"
            output_file.write_text(markdown, encoding="utf-8")

            # 5. 记录元数据
            # 判断实际使用的融合方法
            if use_llm_fusion and OpenAI is not None:
                fusion_method = "llm"
            elif reference_content:
                fusion_method = "template"
            else:
                fusion_method = "schema_only"
                
            samples.append(
                {
                    "kind": "fused",  # 标记为融合文档
                    "component": component_type,
                    "title": schema_data.get("title", component_type),
                    "has_reference": reference_file.exists(),
                    "fusion_method": fusion_method,
                    "source_schema": str(Path("schemas") / schema_file.relative_to(schemas_dir)),
                    "source_reference": str(Path("references") / component_type / "index.md") if reference_file.exists() else None,
                    "document": str(output_file.relative_to(output_dir.parent)),
                }
            )
            print(f"  [{idx}/{total}] ✅ Generated: {component_type}.md ({len(markdown)} bytes)")
            
        except Exception as exc:  # pragma: no cover - 记录异常
            print(f"  [{idx}/{total}] ❌ Error processing {schema_file.name}: {exc}")
            import traceback
            traceback.print_exc()

    print(f"\n✅ Total components documented: {len(samples)}")
    print(f"✅ Documentation output: {output_dir}")
    
    # 统计融合方法
    llm_count = sum(1 for s in samples if s.get("fusion_method") == "llm")
    template_count = sum(1 for s in samples if s.get("fusion_method") == "template")
    schema_only_count = sum(1 for s in samples if s.get("fusion_method") == "schema_only")
    
    print(f"\n📊 Fusion Statistics:")
    print(f"   - LLM fusion: {llm_count} components")
    print(f"   - Template fusion: {template_count} components")
    print(f"   - Schema only: {schema_only_count} components")
    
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
    
    # 尝试使用 uv run graphrag (如果在 uv 环境中)
    try:
        result = subprocess.run(
            ["uv", "run", "graphrag", "init", "--root", str(root_dir)],
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            # 尝试直接调用 graphrag
            result = subprocess.run(
                ["graphrag", "init", "--root", str(root_dir)],
                capture_output=True,
                text=True,
            )
    except FileNotFoundError:
        # uv 不可用,直接调用 graphrag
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

    # 尝试使用 uv run graphrag (如果在 uv 环境中)
    try:
        result = subprocess.run(
            ["uv", "run", "graphrag", "index", "--root", str(root_dir), "--verbose"],
            capture_output=False,  # 直接显示输出
            text=True,
        )
        if result.returncode != 0:
            # 尝试直接调用 graphrag
            result = subprocess.run(
                ["graphrag", "index", "--root", str(root_dir), "--verbose"],
                capture_output=False,
                text=True,
            )
    except FileNotFoundError:
        # uv 不可用,直接调用 graphrag
        result = subprocess.run(
            ["graphrag", "index", "--root", str(root_dir), "--verbose"],
            capture_output=False,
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

    # 修正：project_root 应该是仓库根目录
    # __file__ = .../nl2dsl_mas/src/nl2dsl_mas/build_knowledge_graph.py
    # project_root = .../nl2dsl_mas (向上 3 层)
    project_root = Path(__file__).resolve().parents[2]
    schemas_dir = project_root / "schemas"

    # 使用 src/ubml_graphrag 作为 GraphRAG 根目录
    graphrag_root = project_root / "src" / "ubml_graphrag"
    docs_dir = graphrag_root / "input"

    if not schemas_dir.exists():
        raise FileNotFoundError(f"Schemas directory not found: {schemas_dir}")

    # 自动检测是否可以跳过文档生成步骤
    skip_generation = False
    if docs_dir.exists():
        existing_docs = list(docs_dir.glob("*.md"))
        meta_file = graphrag_root / "metadata.json"
        
        if existing_docs:
            print(f"📁 检测到现有文档: {len(existing_docs)} 个文件在 {docs_dir}")
            
            # 检查是否有 metadata.json (非必需,但建议有)
            if meta_file.exists():
                print(f"✓ 找到 metadata.json")
            else:
                print(f"⚠️  未找到 metadata.json (非必需)")
            
            # 检查 GraphRAG 项目配置
            settings_file = graphrag_root / "settings.yaml"
            if settings_file.exists():
                print(f"✓ 找到 GraphRAG 配置文件")
            else:
                print(f"⚠️  未找到 settings.yaml,将自动初始化")
            
            print()
            print("✅ 前置条件满足,跳过文档生成步骤,直接构建索引\n")
            skip_generation = True
    
    if not skip_generation:
        # 需要重新生成文档
        if docs_dir.exists():
            print("🧹 清理旧文档...")
            shutil.rmtree(docs_dir)
            print("✓ 已清理\n")
        # 加载环境变量 - 从 GraphRAG 项目目录中的 .env 加载百炼配置
        print("🔑 Loading configuration...")
        graphrag_env = graphrag_root / ".env"
        if graphrag_env.exists():
            load_dotenv(dotenv_path=graphrag_env, override=True)
            print(f"✓ Loaded from {graphrag_env}")
        else:
            # 尝试从项目根目录加载
            root_env = project_root / ".env"
            if root_env.exists():
                load_dotenv(dotenv_path=root_env, override=True)
                print(f"✓ Loaded from {root_env}")
            else:
                print(f"⚠️  No .env file found, using system environment variables")

        # 验证百炼 API Key
        if "DASHSCOPE_API_KEY" not in os.environ or os.environ["DASHSCOPE_API_KEY"] == "<YOUR_DASHSCOPE_API_KEY>":
            raise EnvironmentError(
                "\n❌ 错误: 请在 src/ubml_graphrag/.env 中配置 DASHSCOPE_API_KEY（阿里云百炼 API Key）。"
            )
        print(f"✓ API Key configured: {os.environ['DASHSCOPE_API_KEY'][:10]}...\n")

        # 检查是否启用 LLM 融合
        use_llm_fusion = os.environ.get("USE_LLM_FUSION", "true").lower() in ("true", "1", "yes")
        if not use_llm_fusion:
            print("⚠️  LLM fusion disabled, using template-based fusion\n")

        print("=" * 70)
        print("📝 Step 1: Fusing Schema and Reference documents")
        print("=" * 70)
        print("  Strategy: Schema + Reference → Single unified document per component")
        print("  This approach:")
        print("  ✓ Combines technical specs with usage examples")
        print("  ✓ Eliminates duplicate information")
        print("  ✓ Improves RAG retrieval quality")
        print()
        
        fused_records = collect_ubml_samples(
            schemas_dir=schemas_dir,
            references_dir=project_root / "references",
            output_dir=docs_dir,
            use_llm_fusion=use_llm_fusion
        )

        print("\n💾 Saving metadata...")
        metadata = fused_records
        meta_file = graphrag_root / "metadata.json"
        meta_file.write_text(
            json.dumps(metadata, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
        print(f"✓ Metadata saved to {meta_file}")
    else:
        # 跳过文档生成,直接加载现有 metadata
        print("=" * 70)
        print("⏭️  Skipping document generation (using existing documents)")
        print("=" * 70)
        meta_file = graphrag_root / "metadata.json"
        if meta_file.exists():
            with open(meta_file, "r", encoding="utf-8") as f:
                metadata = json.load(f)
            print(f"✓ Loaded existing metadata: {len(metadata)} components")
        else:
            print("⚠️  No metadata.json found, will proceed without metadata")
            metadata = []
        print()

    print("\n" + "=" * 70)
    print("⚙️  Preparing GraphRAG project")
    print("=" * 70)
    ensure_graphrag_project(graphrag_root)
    print("✓ GraphRAG project ready\n")

    print("=" * 70)
    print("🚀 Step 2: Building GraphRAG index with 百炼 (DashScope)")
    print("=" * 70)
    print("  📊 Configuration:")
    print("     • Embedding Model: text-embedding-v4 (1536 dimensions)")
    print("     • LLM Model: qwen-max")
    print("     • Input Documents: {} fused components".format(len(metadata)))
    build_graphrag_index(graphrag_root)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # pragma: no cover - 统一错误提示
        print(f"\n✗ Failed to build knowledge graph: {exc}")
