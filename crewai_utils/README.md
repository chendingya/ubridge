# CrewaiUtils

欢迎使用 CrewaiUtils 模块，基于 [crewAI](https://crewai.com) 驱动。这个模块旨在通过搭建多智能体 AI 系统，充分利用 crewAI 提供的强大而灵活的框架，让多个代理能在复杂任务上高效协作，从而对于原始数据进行整合，扩充原有`schema.json`中字段的描述。

## 安装

请确保你的系统已安装 Python >=3.10 且 <3.14。该项目使用 [UV](https://docs.astral.sh/uv/) 管理依赖与包，带来顺畅的安装与运行体验。

首先，如果你还未安装 uv，请执行：

```bash
pip install uv
```

然后进入项目根目录安装依赖：

（可选）使用 CLI 命令锁定并安装依赖：

```bash
crewai install
```

### 自定义

**将你的模型相关配置写入 `.env` 文件**

- 修改 `src/crewai_utils/config/agents.yaml` 定义你的代理
- 修改 `src/crewai_utils/config/tasks.yaml` 定义你的任务
- 修改 `src/crewai_utils/crew.py` 添加自定义逻辑、工具与特定参数
- 修改 `src/crewai_utils/main.py` 为代理与任务提供自定义输入

## 运行项目

在项目根目录执行以下命令，启动你的 AI 团队并开始任务执行：

```bash
crewai run
```

该命令会初始化 CrewaiUtils 团队，按照配置组装代理并分配任务。

