import os

import anthropic
import streamlit as st

MODEL = "claude-opus-4-8"

# Show title and description.
st.title("💬 Chatbot")
st.write(
    "This is a simple chatbot powered by the Claude API. "
    "No API key needed from you — it's configured in the app's deployment secrets."
)

anthropic_api_key = os.getenv("ANTHROPIC_API_KEY")
if not anthropic_api_key:
    st.error("Missing ANTHROPIC_API_KEY. Add it in the app's Streamlit Cloud secrets.")
else:
    client = anthropic.Anthropic(api_key=anthropic_api_key)

    # Create a session state variable to store the chat messages. This ensures that the
    # messages persist across reruns.
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display the existing chat messages via `st.chat_message`.
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Create a chat input field to allow the user to enter a message. This will display
    # automatically at the bottom of the page.
    if prompt := st.chat_input("What is up?"):

        # Store and display the current prompt.
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Generate a response using the Claude API, streaming it into the chat.
        with st.chat_message("assistant"):
            with client.messages.stream(
                model=MODEL,
                max_tokens=1024,
                messages=[
                    {"role": m["role"], "content": m["content"]}
                    for m in st.session_state.messages
                ],
            ) as stream:
                response = st.write_stream(stream.text_stream)
        st.session_state.messages.append({"role": "assistant", "content": response})
