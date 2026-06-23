"""
Main application entry point.
"""

import os

from dotenv import load_dotenv

from utils.config_loader import load_yaml

from crews.lead_scoring_crew import (
    create_lead_scoring_crew
)

from crews.email_crew import (
    create_email_crew
)

from crews.sales_pipeline import (
    SalesPipeline
)

load_dotenv()

os.environ["OPENAI_MODEL_NAME"] = "gpt-4o-mini"

lead_agents = load_yaml(
    "config/lead_qualification_agents.yaml"
)

lead_tasks = load_yaml(
    "config/lead_qualification_tasks.yaml"
)

email_agents = load_yaml(
    "config/email_engagement_agents.yaml"
)

email_tasks = load_yaml(
    "config/email_engagement_tasks.yaml"
)

lead_scoring_crew = create_lead_scoring_crew(
    lead_agents,
    lead_tasks
)

email_crew = create_email_crew(
    email_agents,
    email_tasks
)

flow = SalesPipeline(
    lead_scoring_crew,
    email_crew
)

result = flow.kickoff()

print(result)