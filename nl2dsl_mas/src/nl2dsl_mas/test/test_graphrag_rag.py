#!/usr/bin/env python3
"""测试 GraphRAG 知识库和 MCP Server 功能."""

from __future__ import annotations

import json
import sys
from pathlib import Path

# 添加项目路径
sys.path.insert(0, str(Path(__file__).parent / "src"))

from nl2dsl_mas.ubml import (
    list_ubml_schemas,
    read_ubml_schema,
    search_ubml_local,
    search_ubml_global,
    get_knowledge_base_status,
)


def test_knowledge_base_status():
    """测试知识库状态."""
    print("\n" + "=" * 60)
    print("测试 1: 知识库状态检查")
    print("=" * 60)

    status = get_knowledge_base_status()
    status_dict = json.loads(status)

    print(f"GraphRAG 根目录: {status_dict['graphrag_root']}")
    print(f"索引是否存在: {status_dict['index_exists']}")
    print(f"Schema 数量: {status_dict['schemas_count']}")
    print(f"向量模型: {status_dict['embedding_model']}")  # text-embedding-v4
    print(f"LLM 模型: {status_dict['llm_model']}")

    if not status_dict["index_exists"]:
        print("\n⚠️  警告: GraphRAG 索引未构建!")
        print("   请先运行: python build_knowledge_graph.py")
        return False

    return True


def test_list_schemas():
    """测试列出所有 Schema."""
    print("\n" + "=" * 60)
    print("测试 2: 列出所有 UBML Schema")
    print("=" * 60)

    result = list_ubml_schemas()
    schemas_dict = json.loads(result)

    print(f"总计 Schema 数量: {schemas_dict['count']}")
    print("前 10 个组件:")
    for i, schema in enumerate(schemas_dict["schemas"][:10], 1):
        print(f"  {i}. {schema}")


def test_read_schema():
    """测试读取单个 Schema."""
    print("\n" + "=" * 60)
    print("测试 3: 读取 button Schema")
    print("=" * 60)

    result = read_ubml_schema("button")
    schema_dict = json.loads(result)

    if "error" in schema_dict:
        print(f"❌ 错误: {schema_dict['error']}")
        return

    print(f"Schema 标题: {schema_dict.get('title', 'N/A')}")
    print(f"描述: {schema_dict.get('description', 'N/A')}")
    print(f"属性数量: {len(schema_dict.get('properties', {}))}")

    if "properties" in schema_dict:
        print("\n前 5 个属性:")
        for i, prop_name in enumerate(list(schema_dict["properties"].keys())[:5], 1):
            prop = schema_dict["properties"][prop_name]
            print(f"  {i}. {prop_name}: {prop.get('type', 'N/A')}")


def test_local_search():
    """测试向量检索 (Local Search)."""
    print("\n" + "=" * 60)
    print("测试 4: 向量检索 - Local Search")
    print("=" * 60)

    queries = [
        "data-grid 组件有哪些必需属性？",
        "button 组件的 type 属性有哪些可选值？",
        "如何配置表单布局？",
    ]

    for i, query in enumerate(queries, 1):
        print(f"\n查询 {i}: {query}")
        print("-" * 60)

        result = search_ubml_local(query, top_k=3)
        result_dict = json.loads(result)

        if result_dict.get("success"):
            print("✓ 查询成功")
            response = result_dict.get("response", "")
            # 只显示前 300 个字符
            print(f"响应摘要: {response[:300]}...")
        else:
            print(f"❌ 查询失败: {result_dict.get('error')}")


def test_global_search():
    """测试知识图谱查询 (Global Search)."""
    print("\n" + "=" * 60)
    print("测试 5: 知识图谱查询 - Global Search")
    print("=" * 60)

    query = "UBML 中数据展示类组件的总体架构是什么？"
    print(f"查询: {query}")
    print("-" * 60)

    result = search_ubml_global(query)
    result_dict = json.loads(result)

    if result_dict.get("success"):
        print("✓ 查询成功")
        response = result_dict.get("response", "")
        print(f"响应摘要: {response[:500]}...")
    else:
        print(f"❌ 查询失败: {result_dict.get('error')}")


def main():
    """运行所有测试."""
    print("\n🚀 开始测试 UBML GraphRAG 知识库...")

    # 测试 1: 状态检查
    if not test_knowledge_base_status():
        print("\n⚠️  跳过后续测试，请先构建知识库")
        return

    # 测试 2: 列出 Schema
    test_list_schemas()

    # 测试 3: 读取 Schema
    test_read_schema()

    # 测试 4: 向量检索
    test_local_search()

    # 测试 5: 知识图谱查询
    test_global_search()

    print("\n" + "=" * 60)
    print("✅ 测试完成!")
    print("=" * 60)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  测试被用户中断")
    except Exception as exc:
        print(f"\n❌ 测试失败: {exc}")
        import traceback

        traceback.print_exc()
