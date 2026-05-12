from langchain.messages import HumanMessage

from app.graphs.math_graph import (
    build_graph
)

agent = build_graph()

messages = [
    HumanMessage(content="Add 3 and 4.")
]

result = agent.invoke({
    "messages": messages,
    "llm_calls": 0,
})

for m in result["messages"]:
    m.pretty_print()
