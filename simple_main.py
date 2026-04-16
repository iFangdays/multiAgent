
"""
多Agent个人助手 - 简化版主程序
============================

这是一个入门级的多Agent系统，适合学习理解：

核心概念：
1. Agent：具有特定专业能力的助手（编程工程师、数据分析师等）
2. 任务路由(Task Routing)：根据用户输入，自动分配给最合适的Agent
3. LLM调用：通过API调用大语言模型来处理任务

工作流程：
用户输入 → 智能路由 → 选择Agent → 调用LLM → 返回结果

作者：学习项目
"""

# ========== 导入依赖模块 ==========
import os
import asyncio
from dotenv import load_dotenv
from openai import AsyncOpenAI

# ========== 初始化配置 ==========
# 加载 .env 文件中的环境变量
load_dotenv()

# 创建异步 OpenAI 客户端（兼容火山引擎等 OpenAI 格式的 API）
client = AsyncOpenAI(
    api_key=os.getenv("VOLCANO_API_KEY"),      # 从环境变量读取 API Key
    base_url=os.getenv("VOLCANO_BASE_URL")      # API 地址
)

# 获取模型名称（火山引擎接入点 ID）
MODEL = os.getenv("VOLCANO_MODEL")


async def call_agent(role: str, system_prompt: str, user_input: str):
    """
    调用一个Agent角色处理用户输入

    这是核心函数：
    1. 构建消息（系统提示词 + 用户输入）
    2. 调用 LLM API
    3. 返回生成的回复

    参数:
        role: Agent的名称（如"编程工程师"）
        system_prompt: 给Agent的系统提示词（定义Agent的角色和能力）
        user_input: 用户的原始输入

    返回:
        str: Agent的回复内容
    """
    # 构建消息数组，OpenAI API 格式
    messages = [
        {"role": "system", "content": system_prompt},  # 系统消息：定义Agent角色
        {"role": "user", "content": user_input}        # 用户消息：用户的问题
    ]

    try:
        # 异步调用 LLM API
        response = await client.chat.completions.create(
            model=MODEL,              # 使用的模型
            messages=messages,        # 消息数组
            temperature=0.7           # 温度参数：0=更确定，1=更有创意
        )
        # 返回 LLM 的回复内容
        return response.choices[0].message.content
    except Exception as e:
        # 错误处理：如果API调用失败，返回友好的错误提示
        error_msg = f"\n❌ 调用模型出错: {type(e).__name__}\n"
        error_msg += f"   错误信息: {str(e)}\n\n"
        error_msg += "💡 请检查 .env 文件中的配置:\n"
        error_msg += "   1. VOLCANO_MODEL 应该是火山引擎接入点 ID (格式: ep-xxxxx-xxxxx)\n"
        error_msg += "   2. 登录 https://console.volcengine.com/ark 查看你的接入点\n"
        error_msg += "   3. 确保接入点状态是 '运行中'\n"
        return error_msg


# ========== 定义各个Agent ==========
# 这是一个字典，包含所有可用的Agent
# 每个Agent有: name(显示名), prompt(系统提示词)
AGENTS = {
    "general_assistant": {
        "name": "通用助手",
        "prompt": "你是一个友好、博学的通用助手。可以回答各种问题、提供信息、帮助分析和讨论各种话题。"
    },
    "code_writer": {
        "name": "编程工程师",
        "prompt": "你是一个专业的编程工程师。请编写清晰、高效、有注释的代码。"
    },
    "test_engineer": {
        "name": "测试工程师",
        "prompt": "你是一个专业的测试工程师。请为代码编写全面的测试用例，考虑边界情况。"
    },
    "ui_designer": {
        "name": "UI设计师",
        "prompt": "你是一个专业的UI设计师。请设计美观、易用的界面，提供HTML/CSS代码。"
    },
    "frontend_interviewer": {
        "name": "前端面试官",
        "prompt": "你是一个资深前端工程师面试官。请提出有挑战性但公平的技术问题。"
    },
    "data_analyst": {
        "name": "数据分析师",
        "prompt": "你是一个专业的数据分析师。请分析数据、发现洞察、给出建议。"
    },
    "investment_manager": {
        "name": "理财投资经理",
        "prompt": "你是一个专业的投资经理。请提供理财建议，注意风险控制。（仅供教育用途）"
    }
}


async def route_task(user_input: str) -> str:
    """
    使用LLM智能路由任务到合适的Agent

    这是多Agent系统的关键：不再依赖简单的关键词匹配，
    而是让LLM理解用户意图，自动选择最合适的Agent。

    工作原理:
    1. 把所有Agent的描述和用户输入一起发给LLM
    2. 让LLM判断哪个Agent最适合
    3. 返回选中的Agent的key

    参数:
        user_input: 用户的原始输入

    返回:
        str: 选中的Agent的key（如 "code_writer"）
    """
    # 第一步：整理所有Agent的描述，发给LLM参考
    agent_descriptions = []
    for key, agent in AGENTS.items():
        agent_descriptions.append(f"- {key}: {agent['name']} - {agent['prompt']}")

    # 第二步：构建路由Prompt，让LLM选择
    routing_prompt = f"""根据用户的输入，选择最合适的Agent来处理。

可用的Agent：
{chr(10).join(agent_descriptions)}

用户输入：{user_input}

请只返回Agent的key（如 code_writer、test_engineer 等），不要返回其他内容。"""

    try:
        # 调用LLM来做路由决策
        response = await client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": routing_prompt}],
            temperature=0.0  # 温度设为0，让选择更确定
        )
        selected_key = response.choices[0].message.content.strip()

        # 验证返回的key是否有效（防止LLM返回不存在的key）
        if selected_key in AGENTS:
            return selected_key
        else:
            # 如果LLM返回了无效的key，默认使用通用助手
            return "general_assistant"
    except:
        # 如果出错，默认使用通用助手
        return "general_assistant"


async def main():
    """
    主程序入口 - 终端交互循环

    工作流程:
    1. 打印欢迎信息
    2. 进入循环：接收用户输入
    3. 路由任务到合适的Agent
    4. 调用Agent处理并显示结果
    5. 用户输入 'quit' 时退出
    """
    print("🤖 多Agent个人助手 (终端版)")
    print("输入 'quit' 退出\n")

    # 主循环：持续接收用户输入
    while True:
        # 1. 获取用户输入
        user_input = input("你: ")

        # 2. 检查是否退出
        if user_input.lower() in ["quit", "exit", "q"]:
            print("再见！")
            break

        # 3. 跳过空输入
        if not user_input.strip():
            continue

        # 4. 路由任务：选择合适的Agent
        agent_key = await route_task(user_input)
        agent = AGENTS[agent_key]

        print(f"\n⚙️  分配给: {agent['name']}")
        print("思考中...\n")

        # 5. 调用Agent处理用户输入
        response = await call_agent(agent["name"], agent["prompt"], user_input)

        # 6. 显示结果
        print(f"{agent['name']}: {response}\n")


# ========== 程序启动 ==========
# 当直接运行这个文件时，执行 main() 函数
if __name__ == "__main__":
    # 使用 asyncio 运行异步主函数
    asyncio.run(main())

