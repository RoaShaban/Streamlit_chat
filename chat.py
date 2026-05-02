import streamlit as st
import random

# to generate random responses
def getResponse(user_input):
    
    greeting = ["Hi!", "Welcome back!", "Hey!"]
    goodbye = ["Bye!", "See you!"]
    polite = ["I'm fine! What about you?"]
    randomResponse = ["Interesting!", "Really?", "That's good!", "Processing ...", "Sorry, I'm just a bot!", f"Did you say {user_input}?"]

    if "Hi" in user_input or "Hello" in user_input:
        randIndx = random.randrange(len(greeting))
        return greeting[randIndx]
    elif "Bye" in user_input:
        randIndx = random.randrange(len(goodbye))
        return goodbye[randIndx]
    elif user_input == "How are you?" or user_input == "How are you doing?":
        return polite[0]
    else:
        randIndx = random.randrange(len(randomResponse))
        return randomResponse[randIndx]

st.title("Chatbot")

# initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


prompt = st.chat_input("Hi there! what can I do for you today?")

if prompt:
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # to add user message to chat history
    st.session_state.messages.append({"role": "user", "content" : prompt})

    response = getResponse(prompt)

    with st.chat_message("assistant"):
        st.markdown(response)

    # to add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content" : response})


