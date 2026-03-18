import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, AIMessage
from dotenv import load_dotenv
import os

# 1. Page Configuration (Must be the very first Streamlit command)
st.set_page_config(
    page_title="Gemini AI Assistant",
    page_icon="✨",
    layout="centered",
    initial_sidebar_state="expanded"
)

# 2. Custom CSS for a sleek, borderless look
st.markdown("""
<style>
    /* Hide the default Streamlit header and footer for a cleaner UI */
    header {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Soften the input box container */
    .stChatFloatingInputContainer {
        padding-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)

load_dotenv()

# 3. Sidebar UI (Settings and branding)
with st.sidebar:
    st.title("✨ Gemini AI")
    st.caption("Powered by Google Gemini 2.5 Flash")
    st.divider()
    
    # Make settings dynamic
    temperature = st.slider("Creativity (Temperature)", min_value=0.0, max_value=1.0, value=0.7, step=0.1)
    st.info("Lower values are more factual, higher values are more creative.")

# 4. Main Chat Interface
st.title("Hi there! 👋")
st.caption("I'm your advanced AI assistant. What's on your mind today?")

# Initialize model with the dynamic temperature from the sidebar
if "model" not in st.session_state:
    st.session_state.model = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=os.getenv("GOOGLE_API_KEY"),
        temperature=temperature
    )

# Initialize chat history with a welcoming first message
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "How can I help you today?"}]

# Render the chat history with custom avatars
for message in st.session_state.messages:
    avatar = "🧑‍💻" if message["role"] == "user" else "✨"
    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

# Chat input at the bottom
if user_input := st.chat_input("Message Gemini..."):
    
    # Render user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(user_input)

    # Convert Streamlit history into LangChain message format for memory
    chat_history = []
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            chat_history.append(HumanMessage(content=msg["content"]))
        elif msg["role"] == "assistant":
            chat_history.append(AIMessage(content=msg["content"]))

    # Render AI response with a smooth loading spinner
    with st.chat_message("assistant", avatar="✨"):
        with st.spinner("Thinking..."):
            # Pass the entire chat history list to the model instead of just user_input
            response = st.session_state.model.invoke(chat_history)
            st.markdown(response.content)
            
    st.session_state.messages.append({"role": "assistant", "content": response.content})


# this is run for command    python -m streamlit run chatbot.py