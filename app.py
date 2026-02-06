import streamlit as st
import pandas as pd
import os
import logging
from dotenv import load_dotenv
from agents.planner import PlannerAgent
from agents.executor import ExecutorAgent
from agents.verifier import VerifierAgent

load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

st.title("AI Operations Assistant")

st.markdown("Enter a task to plan, execute, and verify using AI agents.")

# Session state for history
if 'history' not in st.session_state:
    st.session_state.history = []

user_input = st.text_input("Enter your task:", placeholder="e.g., What is the weather in London?")

if st.button("Run Task"):
    if user_input:
        logger.info(f"Processing task: {user_input}")
        planner = PlannerAgent()
        executor = ExecutorAgent()
        verifier = VerifierAgent()

        with st.spinner("Planning..."):
            plan = planner.create_plan(user_input)
            logger.info(f"Plan created: {plan}")
        
        st.subheader("Plan")
        st.json(plan)

        with st.spinner("Executing..."):
            execution_output = executor.execute(plan)
            results = execution_output["results"]
            logger.info(f"Execution results: {results}")
        
        st.subheader("Execution Results")
        st.write(f"API Calls: {execution_output['api_calls']}, Estimated Cost: ${execution_output['estimated_cost']}")
        for result in results:
            if "github" in result:
                st.write("GitHub Repositories:")
                df = pd.DataFrame(result["github"])
                st.dataframe(df, use_container_width=True)
            elif "weather" in result:
                st.write("Weather Data:")
                df = pd.DataFrame([result["weather"]])
                st.dataframe(df, use_container_width=True)
            elif "error" in result:
                st.error(result["error"])
                logger.error(result["error"])
        
        with st.spinner("Verifying..."):
            final_output = verifier.verify(results)
            logger.info(f"Final output: {final_output}")
        
        st.subheader("Final Output")
        st.success(final_output["summary"])
        st.json(final_output)

        # Add to history
        st.session_state.history.append({
            "task": user_input,
            "summary": final_output["summary"]
        })
    else:
        st.error("Please enter a task.")

# Display history
if st.session_state.history:
    st.subheader("Task History")
    for item in st.session_state.history[-5:]:  # Last 5
        st.write(f"**Task:** {item['task']}")
        st.write(f"**Summary:** {item['summary']}")
        st.divider()