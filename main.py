import os
from dotenv import load_dotenv
#here we load environment variables from a .env file
load_dotenv()

from crewai import Crew, Task
from agents import research_agent, pricing_agent

# print a small status about GROQ key presence 
print("GROQ API Key present:", bool(os.getenv("GROQ_API_KEY")))

task1 = Task(
    description="Find 5 trending products with demand & margin.",
    agent=research_agent,
    expected_output="A list of 5 trending products with demand score."
)

task2 = Task(
    description="Analyze pricing and profit margin for each product.",
    agent=pricing_agent,
    expected_output="A price and profit margin analysis for each product.",
)

crew = Crew(
    agents=[research_agent, pricing_agent],
    tasks=[task1, task2]
)

result = crew.kickoff()
print(result)