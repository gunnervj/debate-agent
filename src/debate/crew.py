from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List

@CrewBase
class Debate():
    """Debate crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    @agent
    def debater_for(self) -> Agent: return Agent(config=self.agents_config['debater_for'], verbose=True)

    @agent
    def debater_against(self) -> Agent: return Agent(config=self.agents_config['debater_against'], verbose=True)

    @agent
    def judge(self) -> Agent: return Agent(config=self.agents_config['judge'], verbose=True)


    @task
    def support_task(self) -> Task: return Task(config=self.tasks_config['support_task'],)

    @task
    def oppose_task(self) -> Task: return Task(config=self.tasks_config['oppose_task'],)

    @task
    def judge_task(self) -> Task: return Task(config=self.tasks_config['judge_task'],)

    @crew
    def crew(self) -> Crew:
        """Creates the Debate crew"""
        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
        )
