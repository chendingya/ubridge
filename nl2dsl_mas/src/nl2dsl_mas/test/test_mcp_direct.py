"""直接测试 MCP 工具功能"""

import sys
sys.path.insert(0, 'src')

from nl2dsl_mas.graphrag_wrapper import run_graphrag_query
import json
import time

print("=" * 60)
print("测试 1: 直接调用 wrapper")
print("=" * 60)

start = time.time()
result = run_graphrag_query('button组件有哪些属性', 'local')
elapsed = time.time() - start

print(f"耗时: {elapsed:.2f} 秒")
print(f"成功: {result.get('success')}")
if result.get('success'):
    print(f"响应长度: {len(result.get('response', ''))} 字符")
    print(f"响应预览: {result.get('response', '')[:200]}...")
else:
    print(f"错误: {result.get('error')}")

print("\n" + "=" * 60)
print("测试 2: 模拟 MCP 工具调用")
print("=" * 60)

# 模拟 MCP 工具
def search_ubml_local(query: str, top_k: int = 5) -> str:
    result = run_graphrag_query(query, method="local", top_k=top_k)
    return json.dumps(result, ensure_ascii=False, indent=2)

start = time.time()
mcp_result = search_ubml_local('button组件有哪些属性')
elapsed = time.time() - start

print(f"耗时: {elapsed:.2f} 秒")
print(f"返回类型: {type(mcp_result)}")
print(f"返回长度: {len(mcp_result)} 字符")
print(f"返回预览: {mcp_result[:300]}...")
