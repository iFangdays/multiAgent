
"""
编程工程师 Agent
================

这是一个具体的 Agent 类，继承自 BaseAgent。

功能:
- 编写代码
- 读取/写入文件
- 执行 Python 代码

这个文件展示了如何创建一个具体的 Agent：
1. 继承 BaseAgent
2. 实现 get_system_prompt() 方法
3. 定义该 Agent 可以使用的工具
"""

from .base_agent import BaseAgent
from tools import execute_python_code, write_file, read_file


class CodeWriter(BaseAgent):
    """
    编程工程师 Agent

    这个 Agent 专注于编程任务，可以：
    - 编写各种语言的代码
    - 读取和写入文件
    - 执行 Python 代码进行测试
    """

    def __init__(self):
        """
        初始化编程工程师 Agent

        在这里定义这个 Agent 可以使用的工具：
        - execute_python_code: 执行 Python 代码
        - write_file: 写入文件
        - read_file: 读取文件
        """
        # 定义工具列表
        tools = [execute_python_code, write_file, read_file]

        # 调用父类（BaseAgent）的初始化方法
        super().__init__(
            name="CodeWriter",        # Agent 名称
            role="编程工程师",          # 角色描述
            tools=tools               # 可以使用的工具
        )

    def get_system_prompt(self) -> str:
        """
        实现抽象方法：返回编程工程师的系统提示词

        系统提示词定义了这个 Agent 的：
        1. 角色定位（你是谁）
        2. 能力范围（你能做什么）
        3. 行为准则（你应该怎么做）

        返回:
            str: 系统提示词内容
        """
        return """You are a professional programming engineer.
Your job is to write clean, efficient, and well-documented code.
You can use the provided tools to read/write files and execute code.
Always explain your code and make sure it's correct before delivering."""

