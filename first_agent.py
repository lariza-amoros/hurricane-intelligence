import asyncio

from nooa import Agent, PredictStrategy, strategy
from nooa.unifiedllm import get_llm_client

llm = get_llm_client("my-model")

class WeatherAgent(Agent, llm=llm):

        @strategy(PredictStrategy())
        async def explain(self, question: str) -> str:
            """
            You are a meteorologist.

            Explain the weather question using
            simple language and no more than
            three sentences.
            """
            ...
        
        @strategy(PredictStrategy())
        async def explain_hurricane(self, category: int) -> str:
            """
            Explain the characteristics of the supplied
            hurricane category using the Saffir-Simpson scale.
            Use exactly the category provided as input.
            """
        
            ...
        
        @strategy(PredictStrategy())
        async def compare_weather_events(self, event1: str, event2: str) -> str:
            """
            Explain the similarities and differences
            between two weather events.
            """
        
            ...    
        
async def main():

    try:

        agent = WeatherAgent()
        explain_hurricane_response = await agent.explain_hurricane(2)
        compare_response = await agent.compare_weather_events(
            "hurricane", "tropical storm"
        )
        print(explain_hurricane_response)
        print(compare_response)
        
               
             
        response = await agent.explain(
            "How do hurricanes form?"
        )

        print(response)

    finally:

        await llm.aclose()

if __name__ == "__main__":

    asyncio.run(main())