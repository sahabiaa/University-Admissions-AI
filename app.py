
import streamlit as st
from agent_system import coordinator

st.set_page_config(
    page_title="University Admissions AI",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 University Admissions AI Assistant by Rameesha & Sahabia")

st.write(
    "Ask questions about university admissions "
    "in English, Urdu, or Roman Urdu."
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

        if message["role"] == "assistant" and "agent" in message:
            st.caption(
                f"Agent: {message['agent']} | "
                f"Source: {message['source']} | "
                f"Page: {message['page']}"
            )

question = st.chat_input("Ask your question...")

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):

        with st.spinner("Processing your question..."):

            try:

                agent, answer, source, page = coordinator(question)

                st.write(answer)

                st.caption(
                    f"Agent: {agent} | "
                    f"Source: {source} | "
                    f"Page: {page}"
                )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "agent": agent,
                    "source": source,
                    "page": page
                })

            except Exception as e:

                st.error(f"Error: {e}")
