#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试ChromaDB搜索功能
"""

import chromadb
import logging

# 配置日志
logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


def test_chromadb():
    """测试ChromaDB搜索功能"""
    try:
        # 连接到ChromaDB
        client = chromadb.PersistentClient(path="./chroma_db")
        collection = client.get_collection("ubml_knowledge")

        # 获取统计信息
        count = collection.count()
        logger.info(f"集合中共有 {count} 条记录")

        # 测试搜索
        test_queries = [
            "数据网格组件",
            "表单输入",
            "按钮事件",
            "分页功能",
            "树形结构",
            "日期选择器"
        ]

        for query in test_queries:
            try:
                results = collection.query(
                    query_texts=[query],
                    n_results=3
                )

                logger.info(f"\n查询: '{query}'")
                logger.info(f"找到 {len(results['ids'][0])} 个结果:")

                for i, (doc_id, document, metadata, distance) in enumerate(zip(
                    results['ids'][0],
                    results['documents'][0],
                    results['metadatas'][0],
                    results['distances'][0]
                )):
                    component_name = metadata.get('component_name', 'Unknown')
                    similarity = 1 - distance
                    logger.info(
                        f"  {i+1}. {component_name} (相似度: {similarity:.3f})")
                    logger.info(
                        f"     描述: {metadata.get('description', 'N/A')[:100]}...")

            except Exception as e:
                logger.error(f"查询 '{query}' 失败: {e}")

        # 测试获取特定组件
        logger.info("\n=== 测试获取特定组件 ===")
        try:
            # 获取前5条记录
            results = collection.get(
                limit=5,
                include=["documents", "metadatas"]
            )

            logger.info("前5条记录:")
            for i, (id, metadata, document) in enumerate(zip(
                results['ids'],
                results['metadatas'],
                results['documents']
            )):
                component_name = metadata.get('component_name', 'Unknown')
                logger.info(f"{i+1}. ID: {id[:8]}... | 组件: {component_name}")
                logger.info(f"   文档: {document[:100]}...")

        except Exception as e:
            logger.error(f"获取记录失败: {e}")

    except Exception as e:
        logger.error(f"测试失败: {e}")


if __name__ == "__main__":
    test_chromadb()
