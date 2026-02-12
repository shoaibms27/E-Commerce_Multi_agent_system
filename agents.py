import os

from crewai import Agent
from crewai.llm import LLM



llm = LLM(
    model="groq/llama-3.1-8b-instant",
    api_key=os.getenv("GROQ_API_KEY"),
)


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
