import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

# -------------------------
# Load Environment Variables
# -------------------------
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("GROQ_API_KEY not found in .env file")
    st.stop()

client = Groq(api_key=api_key)

# -------------------------
# Page Config
# -------------------------
st.set_page_config(
    page_title="AI Code Reviewer",
    page_icon="🤖",
    layout="wide"
)

# -------------------------
# Custom CSS
# -------------------------
st.markdown("""
<style>

.stApp{
    background-color:#0e1117;
    color:white;
}

.main-title{
    text-align:center;
    font-size:42px;
    font-weight:bold;
    color:white;
}

.sub-title{
    text-align:center;
    color:#9ca3af;
    margin-bottom:30px;
}

.stButton>button{
    width:100%;
    background:#2563eb;
    color:white;
    border:none;
    border-radius:10px;
    height:50px;
    font-size:18px;
    font-weight:bold;
}

.stButton>button:hover{
    background:#1d4ed8;
}

.result-box{
    padding:15px;
    border-radius:10px;
    background:#161b22;
    border:1px solid #30363d;
}

</style>
""", unsafe_allow_html=True)

# -------------------------
# Header
# -------------------------
st.markdown(
    '<p class="main-title">🤖 AI Code Reviewer</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="sub-title">Review, Debug and Improve Code using Groq AI</p>',
    unsafe_allow_html=True
)

# -------------------------
# Input Section
# -------------------------

language = st.selectbox(
    "Programming Language",
    [
        "Python",
        "Java",
        "C",
        "C++",
        "JavaScript",
        "SQL",
        "HTML/CSS"
    ]
)

code = st.text_area(
    "Paste Your Code",
    height=350,
    placeholder="Paste your code here..."
)

# -------------------------
# Review Button
# -------------------------

if st.button("🚀 Review Code"):

    if not code.strip():
        st.warning("Please enter some code.")
        st.stop()

    prompt = f"""
You are a Senior Software Engineer.

Analyze the following {language} code.

Give the response in this exact format:

## Bugs Found
- list bugs

## Performance Improvements
- list improvements

## Security Concerns
- list concerns

## Best Practices
- list recommendations

## Corrected Code
Provide corrected code inside code block.

## Test Cases
Provide test cases.

CODE:

{code}
"""

    try:

        with st.spinner("Analyzing Code..."):

            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.3
            )

            review = response.choices[0].message.content

        st.success("Review Completed Successfully!")

        st.markdown("---")
        st.markdown(review)

    except Exception as e:
        st.error(f"Error: {str(e)}")