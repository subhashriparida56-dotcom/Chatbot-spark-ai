import streamlit as st
import time
import requests
import re
import urllib.parse

def ask_wikipedia(query):
    # Properly encode the query (e.g. "black hole" -> "black%20hole")
    encoded_query = urllib.parse.quote(query.strip())
    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{encoded_query}"
    
    # Wikipedia requires a User-Agent header, otherwise it blocks the request!
    headers = {
        'User-Agent': 'SparkAIChatbot/1.0 (Python/Streamlit)'
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=5)
        if response.status_code == 200:
            data = response.json()
            if data.get('type') == 'standard':
                return data.get('extract')
            elif data.get('type') == 'disambiguation':
                return f"There are many things named '{query}'. Could you be more specific?"
        elif response.status_code == 404:
            return f"I couldn't find any factual information on '{query}'."
    except Exception as e:
        return "I am having trouble connecting to the internet right now."
    
    return f"I couldn't find a clear summary for '{query}'."

def chatbot_response(user_input):
    user_input = user_input.lower().strip()
    
    # Broad Conversational Rules
    if re.search(r'\b(hi|hello|hey|greetings|howdy)\b', user_input) and len(user_input) < 15:
        return "Hey! How are you buddy?"
        
    elif re.search(r'\b(fine|good|great|awesome|well|ok)\b', user_input) and len(user_input) < 20:
        return "Nice to hear that! Ask me a factual question, like 'who is elon musk' or 'what is a black hole'."
        
    elif re.search(r'\b(how are you|how do you do|how are u)\b', user_input):
        return "I'm doing great! Just hanging out here waiting to answer your questions."
        
    elif re.search(r'\b(name|who are you|what are you)\b', user_input):
        return "I'm Spark AI, your personal chatbot assistant!"
        
    elif re.search(r'\b(bye|exit|quit|see ya)\b', user_input):
        return "Alright, bye buddy! Take care of yourself."
        
    # General Knowledge Search
    wiki_match = re.search(r'(what is|who is|what are|tell me about|explain) (.*)', user_input)
    if wiki_match:
        query = wiki_match.group(2).strip("?., ")
        if query:
            return ask_wikipedia(query)

    # Fallback to pure search if they just typed a few words without "what is"
    if len(user_input.split()) <= 4:
        summary = ask_wikipedia(user_input)
        if "I couldn't find" not in summary:
            return summary
            
    return "I'm not sure how to answer that yet! Try phrasing it like 'Who is [Name]' or 'What is [Thing]'."

st.set_page_config(page_title="Spark AI Chatbot", page_icon="🤖")

st.title("🤖 Spark AI Chatbot")
st.write("Welcome buddy!! Ask me questions!")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# React to user input
if prompt := st.chat_input("Message Spark AI..."):
    # Display user message
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    response = chatbot_response(prompt)
    
    # Display assistant response
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        # Typing effect
        for chunk in response.split():
            full_response += chunk + " "
            time.sleep(0.04)
            message_placeholder.markdown(full_response + "▌")
        message_placeholder.markdown(full_response)
    
    st.session_state.messages.append({"role": "assistant", "content": full_response})
