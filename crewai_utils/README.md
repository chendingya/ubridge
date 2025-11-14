# CrewaiUtils

欢迎使用 CrewaiUtils 模块，基于 [crewAI](https://crewai.com) 驱动。这个模块旨在通过搭建多智能体 AI 系统，充分利用 crewAI 提供的强大而灵活的框架，让多个代理能在复杂任务上高效协作，从而对于原始数据进行整合，扩充原有`schema.json`中字段的描述。

## 安装

请确保你的系统已安装 Python >=3.10 且 <3.14。该项目使用 [UV](https://docs.astral.sh/uv/) 管理依赖与包，带来顺畅的安装与运行体验。

首先，如果你还未安装 uv，请执行：

```bash
# CrewaiUtils

CrewaiUtils 是一个基于 crewAI 的多智能体自动化工具集，专为批量补全和校验 JSON Schema（如低代码组件的 schema.json）中的 description 字段而设计。它支持多源上下文融合、结构安全校验、精确内容替换等自动化流程，适合大规模 schema 规范化、文档增强等场景。

## 主要特性

- 多智能体协作：采用 researcher（信息搜集）+ reporting_analyst（合成与写入）分工，自动完成 schema 描述补全。
- 上下文融合：自动读取 reference（说明文档）、props（属性定义）等多源文件，辅助生成高质量描述。
- 结构安全校验：写入后自动校验键结构，仅允许 description 字段变化，结构不符自动回滚。
- 精准内容替换：支持基于 SEARCH/REPLACE 块的局部内容替换，适合大文件的细粒度修正。
- 健壮的文件处理：支持 UTF-8/GBK 自动编码识别，缺失文件自动从原 schema 目录补齐。

## 目录结构（概要）

```

crewai_utils/
├── pyproject.toml
├── README.md
├── schemas/ # 原始 schema.json 文件目录
├── old_references/ # 说明文档目录（如 old_references/button-edit/index.md）
├── props/ # 属性定义目录（如 props/button-edit.props.ts）
├── new_schemas/ # 生成的新 schema 输出目录
├── src/
│ └── crewai_utils/
│ ├── main.py # 入口，批量处理所有 schema
│ ├── crew.py # 智能体与流程定义
│ ├── utils.py # JSON 结构对比等工具
│ ├── tools/
│ │ └── custom_tool.py # 文件读写、内容替换等自定义工具
│ └── config/

# CrewaiUtils

CrewaiUtils 是一个基于 crewAI 的多智能体自动化工具集，专为批量补全和校验 JSON Schema（如低代码组件的 schema.json）中的 description 字段而设计。它支持多源上下文融合、结构安全校验、精确内容替换等自动化流程，适合大规模 schema 规范化、文档增强等场景。

## 主要特性

- 多智能体协作：采用 researcher（信息搜集）+ reporting_analyst（合成与写入）分工，自动完成 schema 描述补全。
- 上下文融合：自动读取 reference（说明文档）、props（属性定义）等多源文件，辅助生成高质量描述。
- 结构安全校验：写入后自动校验键结构，仅允许 description 字段变化，结构不符自动回滚。
- 精准内容替换：支持基于 SEARCH/REPLACE 块的局部内容替换，适合大文件的细粒度修正。
- 健壮的文件处理：支持 UTF-8/GBK 自动编码识别，缺失文件自动从原 schema 目录补齐。

## 目录结构（概要）

```
crewai_utils/
├── pyproject.toml
├── README.md
├── schemas/                # 原始 schema.json 文件目录
├── old_references/         # 说明文档目录（如 old_references/button-edit/index.md）
├── props/                  # 属性定义目录（如 props/button-edit.props.ts）
├── new_schemas/            # 生成的新 schema 输出目录
├── src/
│   └── crewai_utils/
│       ├── main.py         # 入口，批量处理所有 schema
│       ├── crew.py         # 智能体与流程定义
│       ├── utils.py        # JSON结构对比等工具
│       ├── tools/
│       │   └── custom_tool.py  # 文件读写、内容替换等自定义工具
│       └── config/
│           ├── agents.yaml # 智能体配置
│           └── tasks.yaml  # 任务配置
└── tests/
```

## 安装与依赖

- Python 3.10 ~ 3.13
- 项目依赖在 `pyproject.toml` 中声明，推荐使用虚拟环境并安装依赖：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e .
```

或使用 `uv`（可选）：

```powershell
pip install uv
uv pip install -e .
```

## 快速开始

1. 准备输入文件：

   - 把待处理的 schema 放到 `schemas/`（文件名格式为 `<name>.schema.json`）。
   - 可选：把参考文档放到 `old_references/<name>/index.md`，props 文件放到 `props/<name>.props.ts`。

2. 运行批量补全流程：

```powershell
# 运行项目入口
crewai run
```

- 输出会写入 `new_schemas/`。
- 若 `new_schemas/<file>` 已存在，默认会跳过该文件。

3. 可选：在需要的情况下使用 ReplaceInFile 工具对 `new_schemas` 下的文件进行精确替换（支持自动从 `schemas` 复制缺失文件）：

```python
from crewai_utils.tools.custom_tool import ReplaceInFileTool
ReplaceInFileTool()._run(
    path="new_schemas/button-edit.schema.json",
    diff='''------- SEARCH
"title": "button-edit"
=======
"title": "button-edit",
"_note": "description updated"
++++++ REPLACE
'''
)
```

## 智能体与任务配置

- `src/crewai_utils/config/agents.yaml`：定义 researcher（信息搜集）和 reporting_analyst（合成与写入）角色、目标与行为。
- `src/crewai_utils/config/tasks.yaml`：定义 `research_task` 与 `reporting_task` 的输入、输出与期望。

## 核心工具说明

- `WriteSchemaFileTool`：将合成后的 schema 写入 `new_schemas/`，自动格式化并校验 JSON。
- `CompareSchemaKeysTool`：对比原始与处理后 schema 的键结构，仅忽略 `description` 字段，确保结构不被破坏。
- `ReplaceInFileTool`：接受严格的 SEARCH/REPLACE 块，对 `new_schemas` 下文件执行精确替换。支持当目标文件不存在时从 `schemas/` 自动复制原始文件。
- `DirectoryReadTool` / `FileReadTool`：用于列举目录与读取文本文件，包含编码回退机制以兼容 UTF-8/GBK 等编码。

## 行为保障与安全措施

- 写入前后均进行了校验：代理在写入前会调用 `CompareSchemaKeysTool` 进行自检，写入完成后有 `after_kickoff` 钩子进行二次校验，若键结构不一致，系统会用原始 schema 覆盖已写入文件以回滚不安全更改。
- 默认跳过已存在的输出文件，避免覆盖；可在 `main.py` 中自定义强制覆盖选项。

## 常见问题

- **如何避免编码错误（例如 GBK 解码失败）？**
  - 工具读取文件时会按 `utf-8`、`utf-8-sig`、`gbk` 的顺序尝试解码；如仍失败可在读取代码中显式指定 `encoding` 或使用 `errors='replace'`。
- **替换块没有生效？**
  - 请确保 `SEARCH` 区块与文件中的内容逐字符精确匹配（包括空格、缩进和换行）。
- **结构校验失败并被回滚，如何查看差异？**
  - 报告任务会在失败时输出缺失/新增键的摘要，必要时可扩展日志到 `new_schemas/validation.log`。

## 贡献与扩展

欢迎提交 issue 或 PR：

- 若需支持更多源文件目录或不同的合并规则，请修改 `crew.py` 与 `agents.yaml`。
- 若需支持更复杂的替换逻辑（例如按 AST 修改），可在 `tools/custom_tool.py` 中添加新的工具。

---
