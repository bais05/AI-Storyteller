import os
os.environ["USE_TF"] = "NO"
os.environ["USE_TORCH"] = "YES"

import streamlit as st
from transformers import pipeline, set_seed

# Page Configuration
st.set_page_config(
    page_title="AI Story Generator",
    page_icon="🚀",
    layout="centered"
)

# Title
st.title("🚀 AI Story Generator")
st.write("Generate short stories using GPT-2 text-generation pipeline")

# Load GPT-2 Model
@st.cache_resource
def load_model():
    generator = pipeline(
        "text-generation",
        model="gpt2"
    )
    return generator

generator = load_model()

# Set Seed
set_seed(42)

# Sidebar Settings
st.sidebar.header("Generation Settings")

max_length = st.sidebar.slider(
    "Maximum Length",
    min_value=50,
    max_value=300,
    value=150,
    step=10
)

temperature = st.sidebar.slider(
    "Temperature",
    min_value=0.1,
    max_value=1.5,
    value=0.8,
    step=0.1
)

# Story Type Selection
story_type = st.selectbox(
    "Choose Story Type",
    [
        "Space Story",
        "Horror Story",
        "Motivational Paragraph",
        "Custom Prompt"
    ]
)

# Default Prompts
default_prompts = {
    "Space Story":
    "In the year 2050, robots started to colonize the asteroid belt, when suddenly they discovered",

    "Horror Story":
    "The cabin in the woods had been abandoned for decades, but tonight, the lights flickered on and",

    "Motivational Paragraph":
    "Even when the odds are stacked against you and the journey feels impossible, you must realize that"
}

# Prompt Input
if story_type == "Custom Prompt":

    prompt = st.text_area(
        "Enter Your Prompt",
        placeholder="Type your own story prompt...",
        height=150
    )

else:

    prompt = st.text_area(
        "Prompt",
        value=default_prompts[story_type],
        height=150
    )

# Story Generation Function
def generate_story(prompt, max_length, temperature):

    outputs = generator(
        prompt,
        max_new_tokens=max_length,
        num_return_sequences=1,
        temperature=temperature,
        do_sample=True,
        truncation=True,
        pad_token_id=50256
    )

    return outputs[0]["generated_text"]

# Generate Button
if st.button("Generate Story"):

    if prompt.strip() == "":
        st.warning("Please enter a prompt!")

    else:

        with st.spinner("Generating Story..."):

            story = generate_story(
                prompt,
                max_length,
                temperature
            )

        st.subheader("Generated Story")
        st.write(story)

        st.success("Story Generated Successfully!")