"""GraphRAG 包装模块

提供 GraphRAG 功能的简单封装，用于 MCP Server 集成。
支持自动初始化和查询功能。
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import logging
import time
from pathlib import Path
from typing import Any
from dotenv import load_dotenv

# logger for graphrag wrapper
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)  # 确保 DEBUG 级别生效

# GraphRAG 根目录
_GRAPHRAG_ROOT = Path(__file__).resolve().parents[2] / "src" / "ubml_graphrag"

# 统一从 GraphRAG 项目目录加载 .env
_env_file = _GRAPHRAG_ROOT / ".env"
if _env_file.exists():
    load_dotenv(dotenv_path=_env_file, override=True)
    logger.debug(f"Loaded environment from {_env_file}")
else:
    logger.warning(f"No .env file found at {_env_file}")


def ensure_graphrag_initialized() -> dict[str, Any]:
	"""确保 GraphRAG 已初始化并返回状态信息"""
	output_dir = _GRAPHRAG_ROOT / "output"
	
	# 检查关键输出文件（新版GraphRAG文件结构）
	required_files = [
		"entities.parquet",
		"relationships.parquet",
		"documents.parquet",
		"text_units.parquet",
		"communities.parquet",
		"community_reports.parquet",
	]
	
	index_exists = all((output_dir / f).exists() for f in required_files)
	
	# 检查LanceDB向量数据库
	lancedb_dir = output_dir / "lancedb"
	lancedb_exists = lancedb_dir.exists() and lancedb_dir.is_dir()
	
	return {
		"graphrag_root": str(_GRAPHRAG_ROOT),
		"index_exists": index_exists and lancedb_exists,
		"output_dir": str(output_dir),
		"settings_file": str(_GRAPHRAG_ROOT / "settings.yaml"),
		"lancedb_exists": lancedb_exists,
	}


def run_graphrag_query(query: str, method: str = "local", **kwargs) -> dict[str, Any]:
	"""运行 GraphRAG 查询
	
	Args:
		query: 查询问题
		method: 查询方法，'local' 或 'global'
		**kwargs: 额外参数
		
	Returns:
		包含查询结果的字典
	"""
	logger.info(f"run_graphrag_query ENTRY: query='{query}', method='{method}', kwargs={kwargs}")
	status = ensure_graphrag_initialized()
	logger.debug(f"ensure_graphrag_initialized returned: {status}")
	
	if not status["index_exists"]:
		logger.warning("Index check failed, returning error")
		return {
			"success": False,
			"error": "GraphRAG index not found. Please run: python src/nl2dsl_mas/build_knowledge_graph.py",
			"status": status,
		}
	
	logger.debug("Building graphrag command...")
	# 使用虚拟环境中的 graphrag 命令
	venv_graphrag = Path(sys.executable).parent / "graphrag.exe"
	graphrag_cmd = str(venv_graphrag) if venv_graphrag.exists() else "graphrag"
	logger.debug(f"graphrag_cmd={graphrag_cmd}, exists={venv_graphrag.exists()}")
	
	# 构建命令
	cmd = [
		graphrag_cmd,
		"query",
		"--root", str(_GRAPHRAG_ROOT),
		"--method", method,
		"--query", query,
	]
	logger.debug(f"Base command built: {cmd[:3]}...")
	
	# 添加可选参数
	if method == "local" and "top_k" in kwargs:
		logger.debug(f"Adding --community-level {kwargs['top_k']}")
		cmd.extend(["--community-level", str(kwargs["top_k"])])
	
	logger.debug(f"Final command: {cmd}")
	logger.debug(f"DASHSCOPE_API_KEY in env: {bool(os.environ.get('DASHSCOPE_API_KEY'))}")
	logger.debug("About to call subprocess.run...")
	
	try:
		# 运行查询（继承当前进程的环境变量，确保 DASHSCOPE_API_KEY 可用）
		logger.info("Starting subprocess.run (this may take 30-60 seconds)...")
		start_time = time.time()
		result = subprocess.run(
			cmd,
			stdin=subprocess.DEVNULL,  # 防止等待 stdin 输入
			capture_output=True,
			text=True,
			timeout=300,  # 300秒超时（5分钟）
			env=os.environ.copy(),  # 继承环境变量
			cwd=str(_GRAPHRAG_ROOT),  # 设置工作目录
		)
		elapsed = time.time() - start_time
		logger.info(f"subprocess.run completed in {elapsed:.2f}s, returncode={result.returncode}")
		
		if result.returncode != 0:
			return {
				"success": False,
				"error": f"GraphRAG query failed: {result.stderr}",
				"query": query,
				"method": method,
			}
		
		# 解析输出
		output = result.stdout.strip()
		
		return {
			"success": True,
			"query": query,
			"method": method,
			"response": output,
			"status": status,
		}
		
	except subprocess.TimeoutExpired:
		return {
			"success": False,
			"error": "Query timeout (>60s)",
			"query": query,
			"method": method,
		}
	except FileNotFoundError:
		return {
			"success": False,
			"error": "GraphRAG CLI not found. Please install: pip install graphrag",
			"query": query,
			"method": method,
		}
	except Exception as e:
		return {
			"success": False,
			"error": f"Unexpected error: {str(e)}",
			"query": query,
			"method": method,
		}


def build_graphrag_index() -> dict[str, Any]:
	"""构建 GraphRAG 索引
	
	Returns:
		包含构建结果的字典
	"""
	try:
		# 获取构建脚本路径
		build_script = Path(__file__).parent / "build_knowledge_graph.py"
		
		if not build_script.exists():
			return {
				"success": False,
				"error": f"Build script not found: {build_script}",
			}
		
		# 运行构建脚本
		result = subprocess.run(
			[sys.executable, str(build_script)],
			capture_output=True,
			text=True,
			timeout=1800,  # 30分钟超时
		)
		
		if result.returncode != 0:
			return {
				"success": False,
				"error": f"Build failed: {result.stderr}",
				"stdout": result.stdout,
			}
		
		return {
			"success": True,
			"message": "GraphRAG index built successfully",
			"output": result.stdout,
		}
		
	except subprocess.TimeoutExpired:
		return {
			"success": False,
			"error": "Build timeout (>30min)",
		}
	except Exception as e:
		return {
			"success": False,
			"error": f"Unexpected error: {str(e)}",
		}


def get_index_stats() -> dict[str, Any]:
	"""获取索引统计信息"""
	try:
		import pandas as pd
		
		output_dir = _GRAPHRAG_ROOT / "output"
		
		if not output_dir.exists():
			return {
				"indexed": False,
				"message": "Output directory not found",
			}
		
		stats = {
			"indexed": True,
			"graphrag_root": str(_GRAPHRAG_ROOT),
		}
		
		# 尝试读取各种统计数据（新版GraphRAG文件结构）
		try:
			entities = pd.read_parquet(output_dir / "entities.parquet")
			stats["entities_count"] = len(entities)
		except Exception:
			stats["entities_count"] = 0
		
		try:
			relationships = pd.read_parquet(output_dir / "relationships.parquet")
			stats["relationships_count"] = len(relationships)
		except Exception:
			stats["relationships_count"] = 0
		
		try:
			communities = pd.read_parquet(output_dir / "communities.parquet")
			stats["communities_count"] = len(communities)
		except Exception:
			stats["communities_count"] = 0
		
		try:
			documents = pd.read_parquet(output_dir / "documents.parquet")
			stats["documents_count"] = len(documents)
		except Exception:
			stats["documents_count"] = 0
		
		return stats
		
	except ImportError:
		return {
			"indexed": False,
			"error": "pandas not installed",
		}
	except Exception as e:
		return {
			"indexed": False,
			"error": str(e),
		}
