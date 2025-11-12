#!/usr/bin/env python3
"""快速测试：只处理 button 和 checkbox 组件."""

import sys
import os
from pathlib import Path

# 添加 src 到路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root / "src"))

from dotenv import load_dotenv

# 加载环境变量
env_file = project_root / ".env"
if env_file.exists():
    load_dotenv(dotenv_path=env_file, override=True)
    print(f"✅ Loaded .env from: {env_file}")
else:
    print(f"⚠️  .env not found at: {env_file}")

print(f"API Key: {os.environ.get('DASHSCOPE_API_KEY', 'NOT SET')[:20]}...")

from nl2dsl_mas.build_knowledge_graph import (
    _call_llm_for_fusion,
    _template_based_fusion,
)

def quick_test():
    """快速测试两个组件."""
    schemas_dir = project_root / "schemas"
    references_dir = project_root / "references"
    output_dir = project_root / "test_quick_output"
    output_dir.mkdir(exist_ok=True)
    
    # test_components = ["button", "checkbox"]
    test_components = ["button"]

    
    for component in test_components:
        print(f"\n{'='*70}")
        print(f"Testing: {component}")
        print(f"{'='*70}")
        
        schema_file = schemas_dir / f"{component}.schema.json"
        reference_file = references_dir / component / "index.md"
        
        if not schema_file.exists():
            print(f"❌ Schema not found: {schema_file}")
            continue
        
        schema_content = schema_file.read_text(encoding="utf-8")
        
        if reference_file.exists():
            reference_content = reference_file.read_text(encoding="utf-8")
            print(f"✅ Found reference")
        else:
            reference_content = ""
            print(f"⚠️  No reference")
        
        # LLM 融合
        print(f"\n🤖 LLM Fusion:")
        result_llm = _call_llm_for_fusion(schema_content, reference_content, component)
        output_file_llm = output_dir / f"{component}_llm.md"
        output_file_llm.write_text(result_llm, encoding="utf-8")
        print(f"✅ Saved to: {output_file_llm.name} ({len(result_llm)} bytes)")
        
        # 模板融合
        print(f"\n📝 Template Fusion:")
        result_template = _template_based_fusion(schema_content, reference_content, component)
        output_file_template = output_dir / f"{component}_template.md"
        output_file_template.write_text(result_template, encoding="utf-8")
        print(f"✅ Saved to: {output_file_template.name} ({len(result_template)} bytes)")
    
    print(f"\n{'='*70}")
    print(f"✅ Quick test completed!")
    print(f"📁 Output: {output_dir}")
    print(f"{'='*70}")

if __name__ == "__main__":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    quick_test()
