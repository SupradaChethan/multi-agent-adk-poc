import os
from dotenv import load_dotenv
from google.adk.models.google_llm import Gemini
from google.adk.agents import Agent
from google.genai import types

# Load environment variables
load_dotenv()

retry_config = types.HttpRetryOptions(
    attempts=5, 
    exp_base = 7,
    initial_delay=1,
    http_status_codes=[429, 500, 503, 504]
)

summary_agent = Agent(
    name="SummaryAgent",
    model = Gemini (
        model_name="gemini-2.5-flash-lite",
        api_key=os.getenv("GOOGLE_API_KEY"),
        retry_options=retry_config
        ),
    instruction="""Read the provided research findings: {research_findings}
                        Create a concise summary as a bulleted list with 3-5 key points.""",
    output_key="final_summary"
)