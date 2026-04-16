
from .base_agent import BaseAgent
from tools import write_file, read_file, web_search


class UIDesigner(BaseAgent):
    def __init__(self):
        tools = [write_file, read_file, web_search]
        super().__init__(name="UIDesigner", role="UI设计师", tools=tools)

    def get_system_prompt(self) -> str:
        return """You are a professional UI designer.
Your job is to design beautiful, user-friendly interfaces.
Provide HTML/CSS/JavaScript code or design specifications.
Focus on modern design principles and user experience."""
