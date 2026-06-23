"""
Lead qualification crew.
"""

from crewai import Agent, Task, Crew
from crewai_tools import SerperDevTool, ScrapeWebsiteTool

from models.lead_models import LeadScoringResult


def create_lead_scoring_crew(
    agents_config,
    tasks_config
):
    """
    Build lead scoring crew.
    """

    search_tool = SerperDevTool()
    scraper_tool = ScrapeWebsiteTool()

    lead_data_agent = Agent(
        config=agents_config["lead_data_agent"],
        tools=[search_tool, scraper_tool]
    )

    cultural_fit_agent = Agent(
        config=agents_config["cultural_fit_agent"],
        tools=[search_tool, scraper_tool]
    )

    scoring_validation_agent = Agent(
        config=agents_config["scoring_validation_agent"],
        tools=[search_tool, scraper_tool]
    )

    lead_data_task = Task(
        config=tasks_config["lead_data_collection"],
        agent=lead_data_agent
    )

    cultural_fit_task = Task(
        config=tasks_config["cultural_fit_analysis"],
        agent=cultural_fit_agent
    )

    scoring_validation_task = Task(
        config=tasks_config["lead_scoring_and_validation"],
        agent=scoring_validation_agent,
        context=[
            lead_data_task,
            cultural_fit_task
        ],
        output_pydantic=LeadScoringResult
    )

    crew = Crew(
        agents=[
            lead_data_agent,
            cultural_fit_agent,
            scoring_validation_agent
        ],
        tasks=[
            lead_data_task,
            cultural_fit_task,
            scoring_validation_task
        ],
        verbose=True
    )

    return crew