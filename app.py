import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Fetch API key from .env
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("API key not found. Please add GEMINI_API_KEY in .env file.")
else:
    genai.configure(api_key=api_key)

# Streamlit UI
st.title("Simple Gemini Chatbot")

# Input box
user_input = st.text_input("Enter your message:")

# When Submit button is pressed
if st.button("Submit"):
    if user_input.strip() == "":
        st.warning("Please type something.")
    else:
        model = genai.GenerativeModel("models/gemini-2.5-flash")
        response = model.generate_content(user_input)

        st.write("### Response:")
        st.write(response.text)
