import asyncio

from config import llm
from agents.data_agent import HurricaneDataAgent

async def main():
    try:
        agent = HurricaneDataAgent()

        df, assessment = await agent.run(
            "FIONA",
            2022
        )

        print("\nHURRICANE OBSERVATIONS")
        print(df.head())

        print("\nDATA QUALITY ASSESSMENT")
        print(assessment)

    finally:
        await llm.aclose()

if __name__ == "__main__":
    asyncio.run(main())