
"""
Agent 基类模块
==============

这是所有 Agent 的基类（抽象基类），定义了 Agent 的通用行为。

什么是基类？
- 基类就像是一个模板，定义了所有子类都应该有的属性和方法
- 其他具体的 Agent（如 CodeWriter、DataAnalyst）继承这个基类
- 这样可以避免重复代码，保持代码结构一致

核心概念：
1. LLM：大语言模型，负责理解和生成文本
2. Tools：Agent 可以使用的工具（如执行代码、读写文件等）
3. Agent Executor：LangChain 的组件，负责协调 LLM 和 Tools

学习要点：
- ABC（Abstract Base Class）：抽象基类，不能直接实例化
- @abstractmethod：抽象方法，子类必须实现
- LangChain Agent：LangChain 提供的 Agent 框架
"""

from abc import ABC, abstractmethod
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.agents import create_tool_calling_agent, AgentExecutor
from config.settings import VOLCANO_API_KEY, VOLCANO_BASE_URL, VOLCANO_MODEL


class BaseAgent(ABC):
    """
    Agent 抽象基类

    所有具体的 Agent 都应该继承这个类，并实现 get_system_prompt() 方法。

    属性:
        name: Agent 的名称（如 "CodeWriter"）
        role: Agent 的角色描述（如 "编程工程师"）
        tools: Agent 可以使用的工具列表
        llm: 大语言模型实例
        agent: LangChain 的 Agent 对象
        agent_executor: Agent 执行器，负责运行 Agent
    """

    def __init__(self, name: str, role: str, tools: list):
        """
        初始化 Agent

        参数:
            name: Agent 的名称
            role: Agent 的角色描述
            tools: Agent 可以使用的工具列表
        """
        # 保存基本信息
        self.name = name
        self.role = role
        self.tools = tools

        # ========== 初始化 LLM ==========
        # 使用 ChatOpenAI 连接火山引擎（兼容 OpenAI API 格式）
        self.llm = ChatOpenAI(
            model=VOLCANO_MODEL,              # 使用的模型
            api_key=VOLCANO_API_KEY,          # API Key
            base_url=VOLCANO_BASE_URL,        # API 地址
            temperature=0                      # 温度设为 0，让输出更确定
        )

        # ========== 创建 Agent ==========
        # 调用 _create_agent() 方法创建 LangChain Agent
        self.agent = self._create_agent()

        # ========== 创建 Agent 执行器 ==========
        # AgentExecutor 负责协调 LLM 和 Tools，处理对话流程
        self.agent_executor = AgentExecutor(
            agent=self.agent,      # 上面创建的 Agent
            tools=self.tools,       # Agent 可以使用的工具
            verbose=True            # 详细输出，方便调试
        )

    @abstractmethod
    def get_system_prompt(self) -> str:
        """
        获取 Agent 的系统提示词（抽象方法，子类必须实现）

        系统提示词定义了 Agent 的角色、能力和行为方式。
        每个具体的 Agent 都需要根据自己的角色来实现这个方法。

        返回:
            str: 系统提示词内容
        """
        pass

    def _create_agent(self):
        """
        创建 LangChain 的工具调用 Agent

        这是一个内部方法，用于构建 Agent 的 Prompt 和创建 Agent 对象。

        工作原理:
        1. 定义 Prompt 模板（系统提示词 + 对话历史 + 工具调用占位符）
        2. 使用 create_tool_calling_agent 创建 Agent

        返回:
            LangChain Agent 对象
        """
        # 构建 Prompt 模板
        prompt = ChatPromptTemplate.from_messages([
            # 1. 系统消息：Agent 的角色定义（由子类提供）
            ("system", self.get_system_prompt()),
            # 2. 对话历史：占位符，会被实际的对话消息替换
            MessagesPlaceholder(variable_name="messages"),
            # 3. 工具调用占位符：LangChain 内部使用，用于处理工具调用
            MessagesPlaceholder(variable_name="agent_scratchpad"),
        ])

        # 创建支持工具调用的 Agent
        return create_tool_calling_agent(
            self.llm,    # LLM 实例
            self.tools,   # 工具列表
            prompt        # Prompt 模板
        )

    async def ainvoke(self, input_data: dict):
        """
        异步调用 Agent（异步版本）

        参数:
            input_data: 输入数据，格式: {"messages": [("user", "用户问题")]}

        返回:
            Agent 的执行结果
        """
        return await self.agent_executor.ainvoke(input_data)

