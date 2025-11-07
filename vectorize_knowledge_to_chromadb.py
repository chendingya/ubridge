#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# sentence_transformers无法安装
"""
将knowledge_records.json中的知识向量化存储到ChromaDB
"""

import json
import os
import uuid
from typing import List, Dict, Any
import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer
import logging

# 配置日志
logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class KnowledgeVectorStore:
    """知识向量化存储类"""

    def __init__(self, persist_directory: str = "./chroma_db"):
        """
        初始化向量存储

        Args:
            persist_directory: ChromaDB持久化存储目录
        """
        self.persist_directory = persist_directory
        self.client = chromadb.PersistentClient(path=persist_directory)
        self.collection = None
        self.embedding_model = None

    def init_embedding_model(self, model_name: str = "all-MiniLM-L6-v2"):
        """
        初始化嵌入模型

        Args:
            model_name: 模型名称，默认使用多语言模型
        """
        try:
            self.embedding_model = SentenceTransformer(model_name)
            logger.info(f"成功加载嵌入模型: {model_name}")
        except Exception as e:
            logger.error(f"加载嵌入模型失败: {e}")
            # 尝试使用其他模型
            try:
                self.embedding_model = SentenceTransformer(
                    "paraphrase-multilingual-MiniLM-L12-v2")
                logger.info(
                    "成功加载备用嵌入模型: paraphrase-multilingual-MiniLM-L12-v2")
            except Exception as e2:
                logger.error(f"加载备用嵌入模型也失败: {e2}")
                raise

    def init_collection(self, collection_name: str = "ubml_knowledge"):
        """
        初始化ChromaDB集合

        Args:
            collection_name: 集合名称
        """
        try:
            # 删除已存在的集合（如果需要重新创建）
            try:
                self.client.delete_collection(name=collection_name)
                logger.info(f"删除已存在的集合: {collection_name}")
            except:
                pass

            # 创建新集合
            self.collection = self.client.create_collection(
                name=collection_name,
                metadata={"description": "UBML组件知识库"}
            )
            logger.info(f"成功创建集合: {collection_name}")
        except Exception as e:
            logger.error(f"创建集合失败: {e}")
            raise

    def prepare_text_for_embedding(self, record: Dict[str, Any]) -> str:
        """
        为知识记录准备用于向量化的文本

        Args:
            record: 知识记录

        Returns:
            组合的文本字符串
        """
        text_parts = []

        # 添加组件名称
        if record.get("component_name"):
            text_parts.append(f"组件名称: {record['component_name']}")

        # 添加组件类型
        if record.get("component_type"):
            text_parts.append(f"组件类型: {record['component_type']}")

        # 添加描述
        if record.get("description"):
            text_parts.append(f"描述: {record['description']}")

        # 添加属性信息
        if record.get("properties"):
            text_parts.append("属性:")
            for prop_name, prop_info in record["properties"].items():
                prop_desc = prop_info.get("description", "")
                prop_type = prop_info.get("type", "")
                text_parts.append(
                    f"  - {prop_name} ({prop_type}): {prop_desc}")

        # 添加事件信息
        if record.get("events"):
            text_parts.append("事件:")
            for event_name, event_info in record["events"].items():
                event_desc = event_info.get("description", "")
                text_parts.append(f"  - {event_name}: {event_desc}")

        # 添加方法信息
        if record.get("methods"):
            text_parts.append("方法:")
            for method_name, method_info in record["methods"].items():
                method_desc = method_info.get("description", "")
                text_parts.append(f"  - {method_name}: {method_desc}")

        # 添加示例
        if record.get("example"):
            text_parts.append(f"示例: {record['example']}")

        return " ".join(text_parts)

    def generate_embeddings(self, texts: List[str]) -> List[List[float]]:
        """
        生成文本嵌入向量

        Args:
            texts: 文本列表

        Returns:
            嵌入向量列表
        """
        if not self.embedding_model:
            raise ValueError("嵌入模型未初始化")

        try:
            embeddings = self.embedding_model.encode(texts)
            return embeddings.tolist()
        except Exception as e:
            logger.error(f"生成嵌入向量失败: {e}")
            raise

    def store_knowledge(self, json_file_path: str):
        """
        将JSON知识文件存储到ChromaDB

        Args:
            json_file_path: JSON文件路径
        """
        # 加载知识数据
        try:
            with open(json_file_path, 'r', encoding='utf-8') as f:
                knowledge_data = json.load(f)
            logger.info(f"成功加载知识文件: {json_file_path}")
        except Exception as e:
            logger.error(f"加载知识文件失败: {e}")
            raise

        # 提取知识记录
        records = knowledge_data.get("knowledge_records", [])
        if not records:
            logger.warning("没有找到知识记录")
            return

        logger.info(f"找到 {len(records)} 条知识记录")

        # 准备数据
        ids = []
        documents = []
        metadatas = []

        for i, record in enumerate(records):
            # 生成唯一ID
            record_id = str(uuid.uuid4())
            ids.append(record_id)

            # 准备文档文本
            doc_text = self.prepare_text_for_embedding(record)
            documents.append(doc_text)

            # 准备元数据
            metadata = {
                "component_name": record.get("component_name", ""),
                "component_type": record.get("component_type", ""),
                "description": record.get("description", ""),
                "source_file": record.get("source_file", ""),
                "record_index": i
            }
            metadatas.append(metadata)

        # 生成嵌入向量
        logger.info("正在生成嵌入向量...")
        embeddings = self.generate_embeddings(documents)

        # 批量存储到ChromaDB
        batch_size = 100
        total_batches = (len(records) + batch_size - 1) // batch_size

        for batch_idx in range(total_batches):
            start_idx = batch_idx * batch_size
            end_idx = min((batch_idx + 1) * batch_size, len(records))

            batch_ids = ids[start_idx:end_idx]
            batch_documents = documents[start_idx:end_idx]
            batch_embeddings = embeddings[start_idx:end_idx]
            batch_metadatas = metadatas[start_idx:end_idx]

            try:
                self.collection.add(
                    ids=batch_ids,
                    documents=batch_documents,
                    embeddings=batch_embeddings,
                    metadatas=batch_metadatas
                )
                logger.info(f"批次 {batch_idx + 1}/{total_batches} 存储完成")
            except Exception as e:
                logger.error(f"批次 {batch_idx + 1} 存储失败: {e}")
                raise

        logger.info(f"成功存储 {len(records)} 条知识记录到ChromaDB")

    def search_similar_knowledge(self, query: str, n_results: int = 5) -> Dict[str, Any]:
        """
        搜索相似知识

        Args:
            query: 查询文本
            n_results: 返回结果数量

        Returns:
            搜索结果
        """
        if not self.collection:
            raise ValueError("集合未初始化")

        try:
            # 生成查询嵌入
            query_embedding = self.generate_embeddings([query])[0]

            # 搜索
            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=n_results
            )

            return results
        except Exception as e:
            logger.error(f"搜索失败: {e}")
            raise

    def get_collection_stats(self) -> Dict[str, Any]:
        """
        获取集合统计信息

        Returns:
            统计信息
        """
        if not self.collection:
            raise ValueError("集合未初始化")

        try:
            count = self.collection.count()
            return {
                "collection_name": self.collection.name,
                "document_count": count,
                "persist_directory": self.persist_directory
            }
        except Exception as e:
            logger.error(f"获取统计信息失败: {e}")
            raise


def main():
    """主函数"""
    # 配置参数
    json_file_path = "knowledge_records.json"
    persist_directory = "./chroma_db"
    collection_name = "ubml_knowledge"

    # 检查文件是否存在
    if not os.path.exists(json_file_path):
        logger.error(f"知识文件不存在: {json_file_path}")
        return

    # 创建向量存储
    vector_store = KnowledgeVectorStore(persist_directory)

    try:
        # 初始化
        logger.info("初始化嵌入模型...")
        vector_store.init_embedding_model()

        logger.info("初始化ChromaDB集合...")
        vector_store.init_collection(collection_name)

        # 存储知识
        logger.info("开始存储知识到ChromaDB...")
        vector_store.store_knowledge(json_file_path)

        # 显示统计信息
        stats = vector_store.get_collection_stats()
        logger.info(f"存储完成! 统计信息: {stats}")

        # 测试搜索功能
        logger.info("测试搜索功能...")
        test_queries = [
            "数据网格组件",
            "表单输入",
            "按钮事件",
            "分页功能"
        ]

        for query in test_queries:
            try:
                results = vector_store.search_similar_knowledge(
                    query, n_results=3)
                logger.info(f"查询 '{query}' 找到 {len(results['ids'][0])} 个结果")

                for i, (doc_id, document, metadata, distance) in enumerate(zip(
                    results['ids'][0],
                    results['documents'][0],
                    results['metadatas'][0],
                    results['distances'][0]
                )):
                    logger.info(
                        f"  结果 {i+1}: {metadata.get('component_name', 'Unknown')} (相似度: {1-distance:.3f})")
            except Exception as e:
                logger.warning(f"测试查询 '{query}' 失败: {e}")

        logger.info("向量化存储完成!")

    except Exception as e:
        logger.error(f"向量化存储失败: {e}")
        raise


if __name__ == "__main__":
    main()
