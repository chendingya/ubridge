#!/usr/bin/env python3
"""测试schema_to_markdown函数是否能正确处理忽略字段和事件信息."""

import json
from src.nl2dsl_mas.build_knowledge_graph import schema_to_markdown

# 测试数据，模拟lookup.schema.json的内容
test_schema = {
    "title": "lookup",
    "description": "A Farris Input Component",
    "type": "object",
    "properties": {
        "id": {
            "description": "The unique identifier for a combo list",
            "type": "string"
        },
        "type": {
            "description": "The type string of number combo list component",
            "type": "string",
            "default": "lookup"
        }
    },
    "required": ["type"],
    "ignore": [
        "id",
        "appearance",
        "binding",
        "visible"
    ],
    "events": {
        "dictPicking": "帮助前事件",
        "dictPicked": "帮助后事件",
        "beforeSelectData": "数据选择确认前事件",
        "beforeLoadData": "数据加载前事件"
    }
}

def main():
    """测试schema_to_markdown函数."""
    result = schema_to_markdown("lookup", test_schema)
    print("生成的Markdown内容:")
    print("=" * 50)
    print(result)
    
    # 检查是否包含忽略字段和事件信息
    if "## 忽略字段" in result:
        print("\n✓ 成功包含忽略字段信息")
    else:
        print("\n✗ 缺少忽略字段信息")
        
    if "## 支持事件" in result:
        print("✓ 成功包含事件信息")
    else:
        print("✗ 缺少事件信息")

if __name__ == "__main__":
    main()