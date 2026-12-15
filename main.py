import argparse
import asyncio
import json
import time

from pathlib import Path
from config import llm
from agents.data_agent import HurricaneDataAgent
from agents.analysis_agent import HurricaneAnalysisAgent
from agents.review_agent import HurricaneReviewAgent
from tools.visualization import create_visualizations

async def main(name: str, year: int):

    output = (
        Path("outputs")
        / f"{name.lower()}_{year}"
    )

    output.mkdir(
        parents=True,
        exist_ok=True
    )

    start = time.perf_counter()

    try:
        # Initialize the agents
        data_agent = HurricaneDataAgent()
        analysis_agent = HurricaneAnalysisAgent()
        review_agent = HurricaneReviewAgent()

        # Execute Agent 1
        print("\nRunning Data Agent...")

        df, assessment = await data_agent.run(
            name,
            year
        )

        # Execute Agent 2
        print("\nRunning Analysis Agent...")

        metrics, analysis = await analysis_agent.run(
            df,
            assessment
        )

        # Execute Agent 3
        print("\nRunning Review Agent...")

        review, report = await review_agent.run(
            f"{name} ({year})",
            metrics,
            analysis
        )
                
        agent_workflow_time = (
            time.perf_counter() - start
        )
        
        llm_execution_time = (
            data_agent.execution_seconds
            + analysis_agent.execution_seconds
            + review_agent.execution_seconds
        )
                
        # Save historical observations
        df.to_csv(
            output / "observations.csv",
            index=False
        )
        
        # Save numerical metrics
        (output / "metrics.json").write_text(
            json.dumps(metrics, indent=2),
            encoding="utf-8"
        )
        
        # Save agent outputs
        results = {
            "data_assessment.md": assessment,
            "analysis.md": analysis,
            "review.md": review,
            "report.md": report
        }

        for filename, content in results.items():
            (output / filename).write_text(
                content,
                encoding="utf-8"
            )
        # Generate visualizations
        create_visualizations(
            df,
            name,
            output
        )
                     
        # Save execution information
        execution = {
            "agents": 3,
            "agentic_method_calls": 4,
            "workflow_seconds": agent_workflow_time,
            "llm_execution_seconds": llm_execution_time,
        }
        
        (output / "execution.json").write_text(
            json.dumps(execution, indent=2),
            encoding="utf-8"
        )
        print("\nWorkflow completed.")
        print(f"Results saved to: {output}")
        print(
            f"Workflow time: "
            f"{agent_workflow_time:.2f} seconds"
        )
    finally:
        await llm.aclose()
        
if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Multi-Agent Hurricane Intelligence"
    )

    parser.add_argument(
        "--hurricane",
        required=True,
        help="Hurricane name"
    )

    parser.add_argument(
        "--year",
        type=int,
        required=True,
        help="Hurricane year"
    )

    args = parser.parse_args()

    asyncio.run(
        main(
            args.hurricane,
            args.year
        )
    )
    