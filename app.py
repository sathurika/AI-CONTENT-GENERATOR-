from dotenv import load_dotenv
import os
import google.generativeai as genai
import streamlit as st

# -----------------------------

# PAGE CONFIG

# -----------------------------

st.set_page_config(
page_title="AI Content Studio",
layout="wide"
)

# -----------------------------

# GEMINI SETUP

# -----------------------------

load_dotenv()

genai.configure(
api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel("gemini-2.5-flash")

# -----------------------------

# SESSION STATE

# -----------------------------

if "history" not in st.session_state:
 st.session_state.history = []

# -----------------------------

# HEADER

# -----------------------------

st.title("AI Content Studio")
st.caption("Generate platform-specific content using Gemini AI")

st.divider()

# -----------------------------

# ANALYTICS

# -----------------------------

col1, col2, col3 = st.columns(3)

with col1:
 st.metric(
"Total Generations",
len(st.session_state.history)
)

with col2:
 st.metric(
"AI Model",
"Gemini Flash"
)

with col3:
 st.metric(
"Status",
"Ready"
)

st.divider()

# -----------------------------

# INPUT SECTION

# -----------------------------

left, right = st.columns(2)

with left:


 topic = st.text_input(
    "Topic",
    placeholder="Example: Summer Skincare"
)

platform = st.selectbox(
    "Platform",
    [
        "Instagram",
        "LinkedIn",
        "YouTube",
        "Twitter/X"
    ]
)


with right:


 tone = st.selectbox(
    "Tone",
    [
        "Professional",
        "Friendly",
        "Educational",
        "Motivational",
        "Luxury"
    ]
)

audience = st.selectbox(
    "Target Audience",
    [
        "Students",
        "Developers",
        "Business Owners",
        "Creators",
        "General Audience"
    ]
)


language = st.selectbox(
"Language",
[
"English",
"Tamil",
"Hindi"
]
)

# -----------------------------

# GENERATE BUTTON

# -----------------------------

generate = st.button(
"Generate Content",
use_container_width=True
)

# -----------------------------

# GENERATION

# -----------------------------

if generate:


 if not topic.strip():
    st.warning("Please enter a topic.")
else:

    prompt = f"""
```

You are a professional content strategist.

Topic: {topic}

Platform: {platform}

Tone: {tone}

Target Audience: {audience}

Language: {language}

Generate the following:

CAPTION:
Create a high-engagement caption.

HASHTAGS:
Generate exactly 10 relevant hashtags.

IMAGE_PROMPT:
Create a detailed AI image generation prompt.

REEL_SCRIPT:
Create a short 30-second reel script.

Format exactly as:

CAPTION:
...

HASHTAGS:
...

IMAGE_PROMPT:
...

REEL_SCRIPT:
...
"""


    with st.spinner("Generating content..."):

        response = model.generate_content(prompt)

        content = response.text

    # Save History

    st.session_state.history.insert(
        0,
        {
            "topic": topic,
            "platform": platform,
            "tone": tone,
            "content": content
        }
    )

    st.success("Content generated successfully.")

    st.divider()

    # -----------------------------
    # RESULT TABS
    # -----------------------------

    tab1, tab2 = st.tabs(
        [
            "Generated Content",
            "Raw Output"
        ]
    )

    with tab1:

        st.markdown(content)

    with tab2:

        st.code(content)

    st.download_button(
        label="Download Content",
        data=content,
        file_name=f"{topic}_content.txt",
        mime="text/plain",
        use_container_width=True
    )


# -----------------------------

# HISTORY

# -----------------------------

st.divider()

st.subheader("Generation History")

if st.session_state.history:


 for item in st.session_state.history:

    with st.expander(
        f"{item['topic']} | {item['platform']} | {item['tone']}"
    ):

        st.text_area(
            "Generated Content",
            item["content"],
            height=200,
            key=f"{item['topic']}_{item['platform']}"
        )


else:

 st.info("No content generated yet.")

