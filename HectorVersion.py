from google import genai
import streamlit as st

client = genai.Client(api_key="AIzaSyDPKesjrjA8LfPsH6q4hYSGiNQJICUaI7o")

st.set_page_config(page_title="Test THAL", page_icon="🤠", layout="centered")
st.title("Proof of Concept")
st.markdown("Question:")

chat = client.chats.create(model="gemma-3n-e4b-it")
#ADD USER INPUT IN STREAMLIT WITH st.number_input
groceries = st.number_input(label= "How much did you spend in groceries? > ", format= "%.2f")
electricity = st.number_input(label= "How much did you spend in electricity? > ", format= "%.2f")
rent = st.number_input(label= "How much did you spend in rent? > ", format= "%.2f")
#VARIABLE CONTENT FOR PROMPT
content = (f"I spent {groceries: .2f} on groceries, {electricity: .2f} on electricity, {rent: .2f} on rent. Did I spend too much money?"
        "You will offer advice on how to reduce my spending. Your answer must be formatted correctly for ease of reading on a GUI"
        "You will tackle each expense directly and offer advice on how to reduce spending if you deem it necessary."
        "My salary is the average US salary of $5500 per month after taxes.")
#AI RESPONSE
response = chat.send_message(content)
st.markdown(response.text)#SHOW AI ANSWER IN STREAMLIT
print(response.text)
#print(response.text)