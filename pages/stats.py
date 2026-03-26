import streamlit as st
import pandas as pd
import json
import os
from datetime import datetime

# Page config
st.set_page_config(
    page_title="Typing Stats",
    page_icon="📊",
    layout="centered"
)

# Define history file path at module level
history_file = "typing_history.json"

# Title
st.title("Typing Statistics")
st.markdown("View your typing test history and performance over time.")

# Initialize session state for history if it doesn't exist
if 'history' not in st.session_state:
    # Try to load history from file
    if os.path.exists(history_file):
        try:
            with open(history_file, "r") as f:
                st.session_state.history = json.load(f)
        except:
            st.session_state.history = []
    else:
        st.session_state.history = []

# Display history as a table if it exists
if st.session_state.history:
    # Convert history to DataFrame
    df = pd.DataFrame(st.session_state.history)
    
    # Calculate average stats
    avg_cpm = df['cpm'].mean()
    avg_accuracy = df['accuracy'].mean()
    total_tests = len(df)
    
    # Display summary metrics
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Tests", total_tests)
    with col2:
        st.metric("Average CPM", round(avg_cpm, 1))
    with col3:
        st.metric("Average Accuracy", f"{round(avg_accuracy, 1)}%")
    
    # Display history table
    st.subheader("Test History")
    st.dataframe(df)
    
    # Clear history button
    if st.button("Clear History"):
        st.session_state.history = []
        if os.path.exists(history_file):
            os.remove(history_file)
        st.success("History cleared!")
        st.rerun()
    
else:
    st.info("No typing test history found. Complete some tests to see your statistics here.")

# Back to test link
st.markdown("---")
if st.button("← Back to Typing Test"):
    st.switch_page("app.py") 