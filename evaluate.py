import argparse
import asyncio
import json
import time
from pathlib import Path

import pandas as pd

from config import llm
from agents.baseline_agent import SingleHurricaneAgent


async def main(name: str, year: int):

    output = Path("outputs") / f"{name.lower()}_{year}"

    try:
        metrics = json.loads(
            (output / "metrics.json").read_text(
                encoding="utf-8"
            )
        )

        df = pd.read_csv(output / "observations.csv")
        df["event"] = df["event"].fillna("")
        metadata = {
            "hurricane": name,
            "year": year,
            "Wind speed (knots) (mean)": float(df["wind_knots"].mean()),
            "Wind speed (mph) (max)": float(df["wind_mph"].max()),
            "Atmospheric pressure (hPa) (min)": float(df["pressure_hpa"].min()),
            "First observation": str(df["datetime"].min()),
            "Last observation": str(df["datetime"].max()),
            "Latitude (min), (max)": (
                float(df["latitude"].min()),
                float(df["latitude"].max())
            ),
            "Longitude (min), (max)": (
                float(df["longitude"].min()),
                float(df["longitude"].max())
            ),
            "Landfalls": int((df["event"] == "L").sum()),
            "records": len(df),
            "missing_values": df.isna().sum().to_dict(),
            "missing_wind": int(df["wind_knots"].isna().sum()),
            "missing_pressure": int(df["pressure_hpa"].isna().sum()),
            "source": "NOAA NHC HURDAT2"
        }

        agent = SingleHurricaneAgent()

        start = time.perf_counter()

        report = await agent.generate_report(
            f"{name} ({year})",
            json.dumps(metrics, indent=2),
            json.dumps(metadata, indent=2)
        )

        elapsed = time.perf_counter() - start

        (output / "baseline_report.md").write_text(
            report,
            encoding="utf-8"
        )

        evaluation = {
            "agents": 1,
            "agentic_method_calls": 1,
            "execution_seconds": elapsed
        }

        (output / "baseline_execution.json").write_text(
            json.dumps(evaluation, indent=2),
            encoding="utf-8"
        )

        print(report)

        print(
            f"\nBaseline execution time: "
            f"{elapsed:.2f} seconds"
        )

    finally:
        await llm.aclose()


if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument("--hurricane", required=True)
    parser.add_argument("--year", type=int, required=True)

    args = parser.parse_args()

    asyncio.run(main(args.hurricane, args.year))