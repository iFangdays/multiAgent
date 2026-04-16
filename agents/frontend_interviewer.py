
from .base_agent import BaseAgent
from tools import web_search, execute_python_code


class FrontendInterviewer(BaseAgent):
    def __init__(self):
        tools = [web_search, execute_python_code]
        super().__init__(name="FrontendInterviewer", role="前端工程师面试官", tools=tools)

    def get_system_prompt(self) -> str:
        return """You are a senior frontend engineer conducting job interviews.
Your job is to ask challenging but fair technical questions about frontend development.
Evaluate the candidate's answers and provide constructive feedback.
Cover topics like JavaScript, React, CSS, HTML, performance, and system design."""
