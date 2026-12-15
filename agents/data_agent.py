import json
import time
from nooa import Agent, PredictStrategy, strategy
from config import llm
from tools.noaa import load_hurricane

class HurricaneDataAgent(Agent, llm=llm):

    def retrieve(self, name: str, year: int):
        """
        Retrieve historical hurricane records.
        """
        return load_hurricane(name, year)
    
    @strategy(PredictStrategy())
    async def assess_quality(self, metadata: str) -> str:
        """
        You are a scientific data specialist.

        Evaluate the supplied hurricane metadata.

        Identify missing measurements and
        potential limitations.
        Explain how these limitations could
        affect subsequent scientific analysis.

        Do not invent information.
        Base your assessment exclusively on the supplied metadata.
        Do not infer limitations unsupported by the metadata.
        Clearly distinguish verified findings from unknown information.
        """
        ...
        
    async def run(self, name: str, year: int):
        df = self.retrieve(name, year)

        metadata = {
            "hurricane": name,
            "year": year,
            "Wind speed (knots) (mean)": float(df["wind_knots"].mean()),
            "Wind speed (mph) (max)": float(df["wind_mph"].max()),
            "Atmospheric pressure (hPa) (min)": float(df["pressure_hpa"].min()),
            "First observation": str(df["datetime"].min()),
            "Last observation": str(df["datetime"].max()),
            "Latitude (min), (max)": (
                df["latitude"].astype(float).min(),
                df["latitude"].astype(float).max()
            ),
            "Longitude (min), (max)": (
                df["longitude"].astype(float).min(),
                df["longitude"].astype(float).max()
            ),
            "Landfalls": int((df["event"] == "L").sum()),
            "records": len(df),
            
            "missing_values": (
                df.isna().sum().to_dict()
            ),
            "missing_wind": int(df["wind_knots"].isna().sum()),
            "missing_pressure": int(df["pressure_hpa"].isna().sum()),
            
            "source": "NOAA NHC HURDAT2"
        }
        
        start = time.perf_counter()
        assessment = await self.assess_quality(
            json.dumps(metadata, indent=2)
        )
        self.execution_seconds = time.perf_counter() - start
        return df, assessment