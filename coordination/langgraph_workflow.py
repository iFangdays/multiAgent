
from typing import TypedDict, Annotated, Sequence
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
from langchain_core.messages import BaseMessage, HumanMessage
from langchain_openai import ChatOpenAI
from config.settings import VOLCANO_API_KEY, VOLCANO_BASE_URL, VOLCANO_MODEL
from agents import CodeWriter, TestEngineer


class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], "add"]
    next: str
    task_result: str


def create_langgraph_workflow():
    llm = ChatOpenAI(
        model=VOLCANO_MODEL,
        api_key=VOLCANO_API_KEY,
        base_url=VOLCANO_BASE_URL,
        temperature=0
    )
    code_writer = CodeWriter()
    test_engineer = TestEngineer()

    def router_node(state: AgentState):
        messages = state["messages"]
        last_message = messages[-1].content if messages else ""
        if "test" in last_message.lower() or "test" in state.get("next", ""):
            return "test_engineer"
        return "code_writer"

    async def code_writer_node(state: AgentState):
        result = await code_writer.ainvoke({"messages": state["messages"]})
        return {
            "messages": [HumanMessage(content=result["output"], name="CodeWriter")],
            "next": "test_engineer",
            "task_result": result["output"]
        }

    async def test_engineer_node(state: AgentState):
        result = await test_engineer.ainvoke({"messages": state["messages"]})
        return {
            "messages": [HumanMessage(content=result["output"], name="TestEngineer")],
            "next": END,
            "task_result": result["output"]
        }

    workflow = StateGraph(AgentState)
    workflow.add_node("code_writer", code_writer_node)
    workflow.add_node("test_engineer", test_engineer_node)
    workflow.set_conditional_entry_point(router_node)
    workflow.add_edge("code_writer", "test_engineer")
    workflow.add_edge("test_engineer", END)

    memory = MemorySaver()
    app = workflow.compile(checkpointer=memory)
    return app
