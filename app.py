import streamlit as st

from memory import get_memories, save_memory
from agent import ask_agent
from tools import calculator

st.title("AI Agent With Memory")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

question = st.text_input("Ask Something")

if st.button("Send"):

    # Auto save memories
    lower_question = question.lower()

    if "my name is" in lower_question:
        save_memory(question)

    elif "i am" in lower_question:
        save_memory(question)

    elif "my favorite" in lower_question or "my favourite" in lower_question:
        save_memory(question)   

    # Calculator Tool
    if question.startswith("calc:"):

        expression = question.replace(
            "calc:",
            ""
        )

        answer = calculator(expression)

    # Gemini + Memory
    else:

        memories = get_memories()

        answer = ask_agent(
            question,
            memories
        )

    # Save chat history
    st.session_state.messages.append(
        ("You", question)
    )

    st.session_state.messages.append(
        ("Agent", str(answer))
    )

# Display chat history
for sender, msg in st.session_state.messages:

    st.write(
        f"**{sender}:** {msg}"
    )