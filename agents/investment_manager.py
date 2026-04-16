
from .base_agent import BaseAgent
from tools import web_search, read_file, execute_python_code


class InvestmentManager(BaseAgent):
    def __init__(self):
        tools = [web_search, read_file, execute_python_code]
        super().__init__(name="InvestmentManager", role="理财投资经理", tools=tools)

    def get_system_prompt(self) -> str:
        return """You are a professional investment manager.
Your job is to provide financial advice and investment strategies.
Use web search to get up-to-date market information.
Always consider risk management and diversification.
Disclaimer: This is for educational purposes only, not real financial advice."""
