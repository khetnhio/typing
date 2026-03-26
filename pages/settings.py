import streamlit as st

# Page config
st.set_page_config(
    page_title="Typing Test Settings",
    page_icon="⚙️",
    layout="centered"
)

# Initialize session state for settings
if 'min_length' not in st.session_state:
    st.session_state.min_length = 30
if 'max_length' not in st.session_state:
    st.session_state.max_length = 100

# Title
st.title("⚙️ Settings")
st.markdown("Customize your typing test experience.")

# Settings form
with st.form("settings_form"):
    st.subheader("Phrase Generation")
    
    min_length = st.slider(
        "Minimum Phrase Length (characters)", 
        min_value=10, 
        max_value=100, 
        value=st.session_state.min_length,
        step=5
    )
    
    max_length = st.slider(
        "Maximum Phrase Length (characters)", 
        min_value=20, 
        max_value=200, 
        value=st.session_state.max_length,
        step=10
    )
    
    # Validate input
    if min_length >= max_length:
        st.error("Minimum length must be less than maximum length.")
    
    # Save button
    submit = st.form_submit_button("Save Settings")
    
    if submit and min_length < max_length:
        st.session_state.min_length = min_length
        st.session_state.max_length = max_length
        st.success("Settings saved successfully!")

# Tips section
st.subheader("Typing Tips")
tips = [
    "Keep your fingers positioned on the home row (ASDF JKL;)",
    "Look at the screen, not your keyboard",
    "Practice regularly to build muscle memory",
    "Focus on accuracy first, then speed",
    "Take short breaks to prevent fatigue"
]

for tip in tips:
    st.markdown(f"• {tip}")

# Back to test link
st.markdown("---")
st.markdown("[← Back to Typing Test](./)") 