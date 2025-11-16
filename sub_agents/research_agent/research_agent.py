import os
from dotenv import load_dotenv
from google.adk.models.google_llm import Gemini
from google.adk.agents import Agent
from google.genai import types
from google.adk.tools import google_search

# Load environment variables
load_dotenv()

retry_config = types.HttpRetryOptions(
    attempts=5, 
    exp_base = 7,
    initial_delay=1,
    http_status_codes=[429, 500, 503, 504]
)

research_agent = Agent(
    name="ResearchAgent",
    model = Gemini (
        model_name="gemini-2.5-flash-lite",
        api_key=os.getenv("GOOGLE_API_KEY"),
        retry_options=retry_config
        ),
    instruction="""You are a specialized research agent. Your only job is to use the
    google_search tool to find 2-3 pieces of relevant information on the given topic and present the findings with citations.""",
    tools=[google_search],
    output_key="research_findings"
)