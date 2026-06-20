from memory import get_memories
from agent import ask_agent

memories = get_memories()

question = input("Ask: ")

answer = ask_agent(
    question,
    memories
)

print("\nAI:")
print(answer)