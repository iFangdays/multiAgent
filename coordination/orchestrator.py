
"""
协调器模块
==========

这是多 Agent 系统的"指挥中心"，负责协调各个 Agent 的工作。

什么是协调器（Orchestrator）？
- 就像一个乐队指挥，决定什么时候让哪个 Agent 出场
- 接收用户输入，判断该交给哪个 Agent 处理
- 调用对应的 Agent，返回结果

核心功能:
1. 任务路由（Task Routing）：把用户请求分配给合适的 Agent
2. 流程编排（Workflow）：在多个 Agent 之间协调工作

这个文件展示了一个简单的协调器实现。
"""

from agents import (
    CodeWriter,
    TestEngineer,
    UIDesigner,
    FrontendInterviewer,
    DataAnalyst,
    InvestmentManager,
)


class Orchestrator:
    """
    协调器类

    负责管理所有 Agent，并将用户请求路由到合适的 Agent。

    属性:
        agents: Agent 字典，key 是 agent_key，value 是 Agent 实例
    """

    def __init__(self):
        """
        初始化协调器

        创建并注册所有可用的 Agent。
        """
        # 初始化所有 Agent，并存入字典
        self.agents = {
            "code_writer": CodeWriter(),              # 编程工程师
            "test_engineer": TestEngineer(),          # 测试工程师
            "ui_designer": UIDesigner(),              # UI设计师
            "frontend_interviewer": FrontendInterviewer(),  # 前端面试官
            "data_analyst": DataAnalyst(),            # 数据分析师
            "investment_manager": InvestmentManager(),  # 理财投资经理
        }

    def route_task(self, task_description: str) -> str:
        """
        简单的任务路由（基于关键词匹配）

        根据用户输入中的关键词，判断该交给哪个 Agent。

        这是一个简化版本，实际项目中可以：
        1. 使用 LLM 来做智能路由（像 simple_main.py 那样）
        2. 使用更复杂的语义匹配

        参数:
            task_description: 用户的任务描述

        返回:
            str: 选中的 Agent 的 key

        工作原理:
            1. 将用户输入转成小写
            2. 检查是否包含某些关键词
            3. 返回对应的 Agent key
        """
        # 将用户输入转成小写，方便匹配
        task_lower = task_description.lower()

        # 检查是否包含编程相关关键词
        if any(keyword in task_lower for keyword in ["code", "program", "function", "python", "javascript"]):
            return "code_writer"
        # 检查是否包含测试相关关键词
        elif any(keyword in task_lower for keyword in ["test", "testing", "pytest"]):
            return "test_engineer"
        # 检查是否包含UI设计相关关键词
        elif any(keyword in task_lower for keyword in ["ui", "design", "interface", "css", "html"]):
            return "ui_designer"
        # 检查是否包含面试相关关键词
        elif any(keyword in task_lower for keyword in ["interview", "frontend", "react", "javascript"]):
            return "frontend_interviewer"
        # 检查是否包含数据分析相关关键词
        elif any(keyword in task_lower for keyword in ["data", "analyze", "visualization", "pandas"]):
            return "data_analyst"
        # 检查是否包含投资相关关键词
        elif any(keyword in task_lower for keyword in ["invest", "finance", "stock", "money"]):
            return "investment_manager"
        # 默认返回编程工程师
        else:
            return "code_writer"

    async def process_request(self, user_input: str):
        """
        处理用户请求（异步方法）

        完整流程:
        1. 路由任务，选择合适的 Agent
        2. 调用该 Agent 处理用户输入
        3. 返回结果

        参数:
            user_input: 用户的原始输入

        返回:
            dict: 结果字典，格式: {"agent": agent_key, "result": agent_result}
        """
        # 第一步：路由任务，选择 Agent
        agent_key = self.route_task(user_input)
        # 从字典中获取 Agent 实例
        agent = self.agents[agent_key]

        # 第二步：调用 Agent 处理用户输入
        # 格式: {"messages": [("user", 用户输入)]}
        result = await agent.ainvoke({"messages": [("user", user_input)]})

        # 第三步：返回结果
        return {"agent": agent_key, "result": result}

