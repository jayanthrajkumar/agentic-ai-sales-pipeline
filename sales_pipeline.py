"""
Sales pipeline workflow.
"""

from crewai import Flow
from crewai.flow.flow import (
    start,
    listen
)


class SalesPipeline(Flow):

    def __init__(
        self,
        lead_scoring_crew,
        email_crew
    ):
        super().__init__()

        self.lead_scoring_crew = lead_scoring_crew
        self.email_crew = email_crew

    @start()
    def fetch_leads(self):

        return [
            {
                "lead_data": {
                    "name": "João Moura",
                    "job_title":
                    "Director of Engineering",

                    "company": "Clearbit",

                    "email":
                    "joao@clearbit.com",

                    "use_case":
                    "Using AI Agents for data enrichment."
                }
            }
        ]

    @listen(fetch_leads)
    def score_leads(self, leads):

        scores = self.lead_scoring_crew.kickoff_for_each(
            leads
        )

        self.state["scores"] = scores

        return scores

    @listen(score_leads)
    def filter_leads(self, scores):

        return [
            lead
            for lead in scores
            if lead["lead_score"].score > 78
        ]

    @listen(filter_leads)
    def write_email(self, leads):

        leads_data = [
            lead.to_dict()
            for lead in leads
        ]

        return self.email_crew.kickoff_for_each(
            leads_data
        )