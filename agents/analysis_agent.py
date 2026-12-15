import json
import time
import pandas as pd
from nooa import Agent, PredictStrategy, strategy
from config import llm


class HurricaneAnalysisAgent(Agent, llm=llm):

    def classify(self, wind_knots: float) -> int:
        """
        Classify hurricane intensity using
        the Saffir-Simpson wind scale.
        """
        if wind_knots >= 137:
            return 5
        elif wind_knots >= 113:
            return 4
        elif wind_knots >= 96:
            return 3
        elif wind_knots >= 83:
            return 2
        elif wind_knots >= 64:
            return 1
        return 0

    def calculate_metrics(self, df) -> dict:
        """
        Calculate deterministic hurricane
        statistics from historical observations.
        """
        valid = df.dropna(subset=["wind_knots"])

        if valid.empty:
            raise ValueError("No valid wind measurements.")

        peak = valid.loc[valid["wind_knots"].idxmax()]

        hurricane_records = valid[valid["status"] == "HU"]

        category = (
            self.classify(hurricane_records["wind_knots"].max())
            if not hurricane_records.empty
            else 0
        )

        correlation = df["wind_knots"].corr(df["pressure_hpa"])

        metrics = {
            "maximum_wind_knots": float(peak["wind_knots"]),
            "maximum_wind_mph": round(float(peak["wind_mph"]), 2),
            "minimum_pressure_hpa": (
                float(df["pressure_hpa"].min())
                if df["pressure_hpa"].notna().any()
                else None
            ),
            "peak_category": category,
            "peak_time": str(peak["datetime"]),
            "peak_latitude": float(peak["latitude"]),
            "peak_longitude": float(peak["longitude"]),

            # Section 7.3 - Additional metrics

            "average_wind_knots": float(df["wind_knots"].mean()),
            "duration_hours": (
                df["datetime"].max() - df["datetime"].min()
            ).total_seconds() / 3600,
            "landfall_records": int((df["event"] == "L").sum()),
            "major_hurricane_observations": int(
                ((df["status"] == "HU") & (df["wind_knots"] >= 96)).sum()
            ),
            "wind_pressure_correlation": (
                None if pd.isna(correlation) else float(correlation)
            )
        }

        return metrics

    @strategy(PredictStrategy())
    async def interpret(
        self,
        metrics: str,
        assessment: str
    ) -> str:
        """
        You are a hurricane scientist.

        Interpret the supplied numerical metrics.

        Explain the hurricane's intensity,
        characteristics and scientific findings.

        Consider the data quality assessment.

        Use only the supplied evidence.

        Do not invent measurements, environmental
        impacts, damage, flooding or casualties.
        """
        ...

    async def run(self, df, assessment: str):
        metrics = self.calculate_metrics(df)
        
        start = time.perf_counter()
        analysis = await self.interpret(
            json.dumps(metrics, indent=2),
            assessment
        )
        self.execution_seconds = time.perf_counter() - start
        return metrics, analysis