import asyncio
import json

from config import llm
from agents.review_agent import HurricaneReviewAgent

async def main():

    metrics = {
        "maximum_wind_mph": 175,
        "peak_category": 5,
        "minimum_pressure_hpa": 908
    }

    incorrect_analysis = """
    The hurricane reached Category 5 with
    maximum sustained winds of 175 mph
    and a minimum central pressure of 908 hPa.

    """

    try:
        agent = HurricaneReviewAgent()

        review = await agent.review(
            json.dumps(metrics),
            incorrect_analysis
        )

        print(review)

    finally:
        await llm.aclose()

if __name__ == "__main__":
    asyncio.run(main())
