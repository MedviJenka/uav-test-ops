from functools import cached_property
from crewai import Task, LLM
from crewai.agents.agent_builder.base_agent import BaseAgent
from uav.settings import Config


class AgentConfig:

    agents: list[BaseAgent]
    tasks: list[Task]
    # Paths relative to the crew module; @CrewBase replaces them with the loaded YAML dicts.
    agents_config: dict = 'config/agents.yaml'
    tasks_config: dict = 'config/tasks.yaml'

    @cached_property
    def llm(self) -> LLM:
        # pydantic-settings reads .env but does not export it to os.environ,
        # so the key must be passed explicitly or the LLM client won't find it.
        return LLM(
            model=Config.OPENAI_MODEL,
            api_key=Config.OPENAI_API_KEY.get_secret_value() or None,
        )
