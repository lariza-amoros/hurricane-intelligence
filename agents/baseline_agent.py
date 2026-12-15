from nooa import Agent, PredictStrategy, strategy
from config import llm

class SingleHurricaneAgent(Agent, llm=llm):

    @strategy(PredictStrategy())
    async def generate_report(
        self,
        hurricane: str,
        metrics: str,
        metadata: str
    ) -> str:
        """
        You are a hurricane scientist.

        Generate a scientific report using
        the supplied numerical metrics
        and data quality metadata.

        Include:

        1. Executive Summary
        2. Hurricane Characteristics
        3. Scientific Interpretation
        4. Validation Findings
        5. Data Limitations
        6. References

        Check your own numerical claims.

        Do not invent measurements or impacts.

        Cite NOAA NHC HURDAT2 as the data source.
        """
        ...