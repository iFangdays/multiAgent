
import streamlit as st
import asyncio
from coordination.orchestrator import Orchestrator


st.set_page_config(page_title="多Agent个人助手", page_icon="🤖")
st.title("🤖 多Agent个人助手")


@st.cache_resource
def get_orchestrator():
    return Orchestrator()


orchestrator = get_orchestrator()

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_input = st.chat_input("你需要什么帮助？")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        placeholder = st.empty()
        placeholder.markdown("思考中...")

        async def process():
            return await orchestrator.process_request(user_input)

        result = asyncio.run(process())
        agent_name = result["agent"]
        output = result["result"]["output"]

        placeholder.markdown(f"**代理: {agent_name}**\n\n{output}")
        st.session_state.messages.append({"role": "assistant", "content": f"**代理: {agent_name}**\n\n{output}"})
