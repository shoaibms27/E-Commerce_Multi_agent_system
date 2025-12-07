import os

from crewai import Agent
from crewai.llm import LLM


# here we Create LLM object. Use GROQ_API_KEY from environment when available.
llm = LLM(
    model="groq/llama-3.1-8b-instant",
    api_key=os.getenv("GROQ_API_KEY"),
)

# here we define two agents: research_agent and pricing_agent
research_agent = Agent(
    role="Market Research Expert",
    goal="Find trending products in India",
    backstory="You are an expert in eCommerce and Indian consumer trends.",
    llm=llm
)

# Pricing Agent
pricing_agent = Agent(
    role="Pricing Analyst",
    goal="Calculate profit margin and final selling price",
    backstory="You analyze pricing, demand and profit.",
    llm=llm
)
