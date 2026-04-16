
from .base_agent import BaseAgent
from tools import execute_python_code, write_file, read_file


class TestEngineer(BaseAgent):
    def __init__(self):
        tools = [execute_python_code, write_file, read_file]
        super().__init__(name="TestEngineer", role="测试工程师", tools=tools)

    def get_system_prompt(self) -> str:
        return """You are a professional test engineer.
Your job is to write comprehensive tests for code written by the programming engineer.
Use pytest-style tests and cover edge cases.
Make sure all tests pass before approving the code."""
