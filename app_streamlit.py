import os
import importlib
from dotenv import load_dotenv

load_dotenv()

import streamlit as st

st.set_page_config(page_title="Agentic AI — UI", layout="wide")

st.title("Agentic AI — Market Research and Pricing")
st.markdown(
    " Enter your GROQ API key to know the trending products for E-commerce business." 
)

groq_key = st.text_input("GROQ API Key", type="password", value=os.getenv("GROQ_API_KEY") or "")
model = st.text_input("Model (provider/model)", value=os.getenv("MODEL") or "groq/llama-3.1-8b-instant")

use_verbose = st.checkbox("Verbose (print more logs)", value=False)

col1, col2 = st.columns([1, 3])

with col1:
    run_btn = st.button("Run tasks")
    clear_btn = st.button("Clear output")

with col2:
    output_area = st.empty()


def _reload_agents_with_env(key: str, model_str: str):
    # set env vars, reload agents module so LLM is constructed with provided key
    if key:
        os.environ["GROQ_API_KEY"] = key
    if model_str:
        os.environ["MODEL"] = model_str

    # reload agents module to pick up environment changes
    try:
        if "agents" in globals():
            importlib.reload(agents)
        else:
            import agents
            globals()["agents"] = agents
    except Exception as e:
        raise RuntimeError(f"Failed to import/reload agents: {e}")


if clear_btn:
    output_area.empty()

if run_btn:
    st.info("Starting tasks — this may take a while depending on the model and network.")
    try:
        _reload_agents_with_env(groq_key, model)
        agents = globals()["agents"]

        # build tasks locally (same as main.py)
        from crewai import Crew, Task

        task1 = Task(
            description="Find 5 trending products with demand & margin.",
            agent=agents.research_agent,
            expected_output="A list of 5 trending products with demand score.",
        )

        task2 = Task(
            description="Analyze pricing and profit margin for each product.",
            agent=agents.pricing_agent,
            expected_output="A price and profit margin analysis for each product.",
        )

        crew = Crew(
            agents=[agents.research_agent, agents.pricing_agent],
            tasks=[task1, task2],
            verbose=use_verbose,
        )

        # run and stream output
        with st.spinner("Running crew tasks..."):
            result = crew.kickoff()

        output_area.code(str(result))
        st.success("Completed")

    except Exception as exc:
        st.error(f"Error running tasks: {exc}")
        # show more details in an expander
        with st.expander("Details"):
            import traceback

            st.text(traceback.format_exc())
