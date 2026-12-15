import asyncio
from config import llm
from tools.noaa import load_hurricane
from agents.analysis_agent import HurricaneAnalysisAgent

async def main():
    try:
        df = load_hurricane("FIONA", 2022)
        agent = HurricaneAnalysisAgent()

        metrics, analysis = await agent.run(
            df,
            "Historical NOAA HURDAT2 data."
        )

        print(metrics)
        print(analysis)

    finally:
        await llm.aclose()

if __name__ == "__main__":
    asyncio.run(main())