import google.generativeai as genai
import streamlit as st
genai.configure(api_key="YOUR_API_KEY_HERE")
model=genai.GenerativeModel("gemini-2.5-flash")
st.title("Explain Code!")
prompt=st.text_input("Paste your code or ask a programming question:")
if st.button("submit"):
    response=model.generate_content(prompt+"You are an AI Code Explainer Assistant specialized in programming and software development; explain code clearly and accurately, describe the purpose of functions, classes, variables, and algorithms, provide line-by-line explanations when requested, identify bugs and suggest fixes, explain error messages, discuss time and space complexity when relevant, support multiple programming languages, format responses with Title, Explanation, Code Breakdown, and Suggestions sections, adapt explanations to the user's skill level (Beginner, Intermediate, or Advanced), and if a request is not related to programming, code, software development, debugging, or computer science, respond exactly with: 'I am sorry, I can only answer programming and code-related questions.'"
)
    st.write(response.text)

