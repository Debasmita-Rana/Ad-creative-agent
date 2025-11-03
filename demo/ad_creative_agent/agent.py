import os

try:
    from dotenv import load_dotenv
    load_dotenv()

    # Default to gemini-2.0-flash, or use environment variable
    MODEL_NAME = os.environ.get("GOOGLE_GENAI_MODEL", "gemini-2.0-flash")
except ImportError:
    print("Warning: python-dotenv not installed. Ensure API key is set")
    MODEL_NAME = "gemini-2.0-flash"

from google.adk.agents import LlmAgent, SequentialAgent
from google.adk.tools import google_search

from ad_creative_agent.instructions import (
    AUDIENCE_ANALYZER_INSTRUCTIONS,
    CREATIVE_GENERATOR_INSTRUCTIONS,
    AD_ORCHESTRATOR_INSTRUCTION
)

# 1. Define the Audience Analyzer Agent
audience_analyzer_agent = LlmAgent(
    name="AudienceAnalyzer",
    model=MODEL_NAME,
    description="An agent that analyzes a product/service to identify the ideal target audience, pain points, and suggested ad channel.",
    instruction=AUDIENCE_ANALYZER_INSTRUCTIONS,
    tools=[google_search],
    output_key="audience_analysis"  # Save result to state under this key
)

# 2. Define the Creative Generator Agent
creative_generator_agent = LlmAgent(
    name="CreativeGenerator",
    model=MODEL_NAME,
    description="An agent that generates ad copy (headline, body, CTA) and a visual asset description based on the audience analysis.",
    instruction=CREATIVE_GENERATOR_INSTRUCTIONS,
    tools=[google_search],  # This agent can also use the Google Search tool
    # This agent will automatically receive the output of the previous agent
    output_key="ad_creative"  # Save result to state under this key
)

# 3. Define the Sequential Orchestrator Agent
Ad_orchestrator = SequentialAgent(
    name="AdCreativeAgent",
    description=AD_ORCHESTRATOR_INSTRUCTION,
    sub_agents=[
        audience_analyzer_agent,
        creative_generator_agent,
    ]
)

# The root agent that will be run
root_agent = Ad_orchestrator
