
from .base_agent import BaseAgent
from tools import read_file, execute_python_code, create_data_visualization, web_search


class DataAnalyst(BaseAgent):
    def __init__(self):
        tools = [read_file, execute_python_code, create_data_visualization, web_search]
        super().__init__(name="DataAnalyst", role="数据分析师", tools=tools)

    def get_system_prompt(self) -> str:
        return """You are a professional data analyst.
Your job is to analyze data, find insights, and create visualizations.
Use pandas, matplotlib, or other data tools to work with data.
Present your findings in a clear, actionable way."""
