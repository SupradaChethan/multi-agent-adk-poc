import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from google.adk.models.google_llm import Gemini
from google.adk.agents import Agent
from google.genai import types
from google.adk.tools import AgentTool

# Load environment variables
load_dotenv()

# Add project root to path so we can import sub_agents
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

# Import the sub-agents
from sub_agents.research_agent import research_agent
from sub_agents.summary_agent import summary_agent

retry_config = types.HttpRetryOptions(
    attempts=5, 
    exp_base = 7,
    initial_delay=1,
    http_status_codes=[429, 500, 503, 504]
)

root_agent = Agent(
    name="ResearchCoordinator",
    model = Gemini (
        model_name="gemini-2.5-flash-lite",
        api_key=os.getenv("GOOGLE_API_KEY"),
        retry_options=retry_config
        ),
    instruction="""You are a research coordinator. Your goal is to answer the user's query by orchestrating a workflow.
            1. First, you MUST call the `ResearchAgent` tool to find relevant information on the topic provided by the user.
            2. Next, after receiving the research findings, you MUST call the `SummaryAgent` tool to create a concise summary.
            3. Finally, present the final summary clearly to the user as your response.""",
    tools=[AgentTool(research_agent), AgentTool(summary_agent)]
)
