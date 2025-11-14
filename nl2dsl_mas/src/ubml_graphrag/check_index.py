"""
验证GraphRAG索引完整性
检查output目录中的必要文件是否存在
"""
import sys
from pathlib import Path

def check_graphrag_index(root_dir: str = "src/ubml_graphrag") -> bool:
    """检查GraphRAG索引是否完整"""
    root_path = Path(root_dir)
    output_dir = root_path / "output"
    
    print(f"🔍 检查GraphRAG索引目录: {output_dir.absolute()}")
    print("=" * 60)
    
    if not output_dir.exists():
        print("❌ output目录不存在！")
        print("   请运行 'python src/nl2dsl_mas/build_knowledge_graph.py' 构建索引")
        return False
    
    # 必需的parquet文件
    required_files = [
        "entities.parquet",
        "relationships.parquet",
        "documents.parquet",
        "text_units.parquet",
        "communities.parquet",
        "community_reports.parquet",
    ]
    
    # LanceDB向量数据库目录
    lancedb_dir = output_dir / "lancedb"
    
    all_good = True
    total_size = 0
    
    print("\n📦 必需文件检查:")
    for filename in required_files:
        filepath = output_dir / filename
        if filepath.exists():
            size_mb = filepath.stat().st_size / 1024 / 1024
            total_size += filepath.stat().st_size
            print(f"  ✅ {filename:<30} ({size_mb:.2f} MB)")
        else:
            print(f"  ❌ {filename:<30} (缺失)")
            all_good = False
    
    print(f"\n🗄️  向量数据库检查:")
    if lancedb_dir.exists() and lancedb_dir.is_dir():
        # 检查LanceDB表
        tables = list(lancedb_dir.glob("*.lance"))
        if tables:
            print(f"  ✅ LanceDB目录存在，包含 {len(tables)} 个表")
            for table in tables[:3]:  # 只显示前3个
                print(f"     - {table.name}")
        else:
            print(f"  ⚠️  LanceDB目录存在但为空")
            all_good = False
    else:
        print(f"  ❌ LanceDB目录不存在")
        all_good = False
    
    # 统计信息
    if all_good:
        print(f"\n📊 索引统计:")
        print(f"  总大小: {total_size / 1024 / 1024:.2f} MB")
        
        # 尝试读取parquet获取记录数
        try:
            import pandas as pd
            entities_df = pd.read_parquet(output_dir / "entities.parquet")
            relationships_df = pd.read_parquet(output_dir / "relationships.parquet")
            docs_df = pd.read_parquet(output_dir / "documents.parquet")
            
            print(f"  实体数: {len(entities_df)}")
            print(f"  关系数: {len(relationships_df)}")
            print(f"  文档数: {len(docs_df)}")
            
        except Exception as e:
            print(f"  ⚠️  无法读取统计信息: {e}")
    
    print("\n" + "=" * 60)
    
    if all_good:
        print("✅ 索引检查通过！可以直接使用。")
        print("\n💡 启动MCP服务器:")
        print("   powershell> .\\start_mcp.ps1")
        print("   或手动: uv run --with fastmcp fastmcp run src/nl2dsl_mas/ubml.py")
        return True
    else:
        print("❌ 索引不完整，需要重新构建。")
        print("\n🔧 构建索引:")
        print("   powershell> python src/nl2dsl_mas/build_knowledge_graph.py")
        print("   或: graphrag index --root src/ubml_graphrag --verbose")
        return False

if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else "src/ubml_graphrag"
    success = check_graphrag_index(root)
    sys.exit(0 if success else 1)
