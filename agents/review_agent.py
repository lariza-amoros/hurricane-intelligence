import json
import time
from nooa import Agent, PredictStrategy, strategy
from config import llm

class HurricaneReviewAgent(Agent, llm=llm):

    @strategy(PredictStrategy())
    async def review(
        self,
        metrics: str,
        analysis: str
    ) -> str:
        """
        You are an independent scientific reviewer.

        Compare the supplied interpretation
        against the original numerical metrics.

        Identify:

        1. Incorrect numerical claims.
        2. Unsupported scientific claims.
        3. Inconsistencies.
        4. Missing information.

        Assign a scientific accuracy score
        from 1 to 5.

        Explain any required corrections.

        Do not introduce unsupported information.
        """
        ...

    @strategy(PredictStrategy())
    async def generate_report(
        self,
        hurricane: str,
        metrics: str,
        analysis: str,
        review: str
    ) -> str:
        """
        Generate a corrected scientific report
        in Markdown format.

        Include the following sections:

        1. Executive Summary
        2. Hurricane Characteristics
        3. Scientific Interpretation
        4. Validation Findings
        5. Data Limitations
        6. References

        Use only supported information.

        Correct inaccuracies identified
        during the scientific review.

        Cite NOAA NHC HURDAT2 as the data source.

        Clearly distinguish historical analysis
        from operational hurricane forecasting.
        """
        ...

    async def run(
        self,
        name,
        metrics,
        analysis
    ):
        metrics_json = json.dumps(metrics, indent=2)

        start = time.perf_counter()
        review = await self.review(
            metrics_json,
            analysis
        )
        self.review_seconds = time.perf_counter() - start

        start = time.perf_counter()
        report = await self.generate_report(
            name,
            metrics_json,
            analysis,
            review
        )
        self.report_seconds = time.perf_counter() - start

        self.execution_seconds = (
            self.review_seconds + self.report_seconds
        )

        return review, report
