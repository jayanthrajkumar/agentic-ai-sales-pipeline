"""
Email engagement crew.
"""

from crewai import Agent, Task, Crew


def create_email_crew(
    agents_config,
    tasks_config
):
    """
    Build email generation crew.
    """

    email_content_specialist = Agent(
        config=agents_config[
            "email_content_specialist"
        ]
    )

    engagement_strategist = Agent(
        config=agents_config[
            "engagement_strategist"
        ]
    )

    email_drafting = Task(
        config=tasks_config[
            "email_drafting"
        ],
        agent=email_content_specialist
    )

    engagement_optimization = Task(
        config=tasks_config[
            "engagement_optimization"
        ],
        agent=engagement_strategist
    )

    crew = Crew(
        agents=[
            email_content_specialist,
            engagement_strategist
        ],
        tasks=[
            email_drafting,
            engagement_optimization
        ],
        verbose=True
    )

    return crew