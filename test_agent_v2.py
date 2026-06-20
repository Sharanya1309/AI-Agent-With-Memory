from memory import get_memories
from agent import ask_agent
from tools import calculator

question = input("Ask: ")

if question.startswith("calc:"):

    expression = question.replace(
        "calc:",
        ""
    )

    answer = calculator(expression)

else:

    memories = get_memories()

    answer = ask_agent(
        question,
        memories
    )

print("\nAgent:")
print(answer)