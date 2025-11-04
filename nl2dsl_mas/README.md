# Nl2DslMas 项目

欢迎来到 Nl2DslMas 智能体团队项目，项目主要由 [crewAI](https://crewai.com) 提供支持。

## 安装

确保您的系统已安装 `Python >=3.10 <3.14`。本项目使用 [UV](https://docs.astral.sh/uv/) 进行依赖管理和包处理，提供无缝的设置和执行体验。

首先，如果您尚未安装 uv，请先安装：

```bash
pip install uv
```

接下来，导航到您的项目目录并安装依赖项：

（可选）使用 CLI 命令锁定依赖项并安装：
```bash
crewai install
```

### 自定义

**将您的 `OPENAI_API_KEY` 添加到 `.env` 文件中**

- 修改 `src/nl2dsl_mas/config/agents.yaml` 来定义您的智能体
- 修改 `src/nl2dsl_mas/config/tasks.yaml` 来定义您的任务
- 修改 `src/nl2dsl_mas/crew.py` 来添加您自己的逻辑、工具和特定参数
- 修改 `src/nl2dsl_mas/main.py` 来为您的智能体和任务添加自定义输入

## 运行项目

要启动您的 AI 智能体团队并开始任务执行，请从项目根文件夹运行以下命令：

```bash
$ crewai run
```

此命令将初始化 NL2DSL-MAS 团队，组装智能体并根据您的配置分配任务。

此示例未修改时，将运行一个关于 LLM 研究的报告，并在根文件夹中创建一个 `report.md` 文件来存储输出。

## 了解 Crew

NL2DSL-MAS 团队由多个 AI 智能体组成，每个智能体都有独特的角色、目标和工作。这些智能体在定义在 `config/tasks.yaml` 中的一系列任务上进行协作，利用它们的集体技能来实现复杂目标。`config/agents.yaml` 文件概述了团队中每个智能体的能力和配置。

111
