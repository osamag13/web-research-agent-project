import streamlit as st
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic()

st.set_page_config(page_title="Web Research Agent", page_icon="🔍")
st.title("🔍 Web Research Agent")
st.write("Ask me anything — I'll search the web for current information!")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input("Ask your question here...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Searching..."):
            response = client.messages.create(
                model="claude-sonnet-4-6",
                max_tokens=1024,
                tools=[{
                    "type": "web_search_20250305",
                    "name": "web_search"
                }],
                messages=st.session_state.messages
            )

            reply_text = ""
            for block in response.content:
                if block.type == "text":
                    reply_text += block.text

            st.write(reply_text)

    st.session_state.messages.append({"role": "assistant", "content": reply_text})
