from langchain.messages import SystemMessage
from app.agents.cal_agents import build_cal_agent
from app.state.state import MessagesState

agent = build_cal_agent()


def llm_call(state: MessagesState):
    """LLM decides whether to call a tool or not"""

    response = agent.invoke(
        state["messages"] + [SystemMessage(content="You are a math assistant.")]
    )
    return {"messages": [response]}