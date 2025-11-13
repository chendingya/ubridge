from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task, after_kickoff, before_kickoff
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from .tools import WriteSchemaFileTool, CompareSchemaKeysTool, DirectoryReadTool, FileReadTool, ReplaceInFileTool
from .utils import compare_json_keys
from pathlib import Path

# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

@CrewBase
class CrewaiUtils():
    """CrewaiUtils crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    
    # If you would like to add tools to your agents, you can learn more about it here:
    # https://docs.crewai.com/concepts/agents#agent-tools
    @agent
    def researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['researcher'], # type: ignore[index]
            verbose=True,
            tools=[DirectoryReadTool(), FileReadTool()]
        )

    @agent
    def reporting_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['reporting_analyst'], # type: ignore[index]
            verbose=True,
            tools=[WriteSchemaFileTool(), CompareSchemaKeysTool(), ReplaceInFileTool()],
        )

    # To learn more about structured task outputs,
    # task dependencies, and task callbacks, check out the documentation:
    # https://docs.crewai.com/concepts/tasks#overview-of-a-task
    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config['research_task'], # type: ignore[index]
        )

    @task
    def reporting_task(self) -> Task:
        return Task(
            config=self.tasks_config['reporting_task'], # type: ignore[index]
            output_file='report.md'
        )

    @crew
    def crew(self) -> Crew:
        """Creates the CrewaiUtils crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
    
    @before_kickoff
    def prepare_inputs(self, inputs):
        # 保存inputs供后续使用
        self.saved_inputs = inputs
        return inputs

    @after_kickoff
    def _post_validate_and_fix(self, output):
        """在 crew 运行完成后，二次校验键结构；若不一致，用原始 schema 覆盖输出文件。

        规则：忽略所有 description 键，仅比较结构。若不一致：
        - 将 {output_dir}/<原文件名> 用 {schema_path} 的原始内容覆盖。
        - 返回简要的处理结果摘要。
        """
        try:
            orig_path = Path(self.saved_inputs.get("schema_path", ""))
            out_dir = Path(self.saved_inputs.get("output_dir", "new_schemas"))
            if not orig_path.exists():
                return "post-validate: original schema not found, skip"
            processed_path = out_dir / orig_path.name
            if not processed_path.exists():
                return f"post-validate: processed not found: {processed_path}"

            ok, info = compare_json_keys(orig_path, processed_path, ignore_key_names=("description",))
            if ok:
                return f"post-validate: keys matched. {info.get('summary','')}"

            # 覆盖输出为原始内容
            processed_path.write_bytes(orig_path.read_bytes())
            return (
                "post-validate: keys mismatch, overwritten processed with original. "
                + info.get("summary", "")
            )
        except Exception as e:
            return f"post-validate: error {e}"
