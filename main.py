
"""
多Agent个人助手 - 完整版主程序
================================

这是使用完整框架的版本（LangChain + 协调器模式）。

与 simple_main.py 的区别:
- simple_main.py: 简化版，适合入门学习
- main.py: 完整版，使用 LangChain 框架，支持 Tools、更复杂的编排

工作流程:
1. 创建 Orchestrator（协调器）
2. 进入循环：接收用户输入
3. 协调器将请求路由给合适的 Agent
4. Agent 可能会调用 Tools（如执行代码）
5. 返回结果给用户

运行方法:
    python main.py
"""

import asyncio
from coordination.orchestrator import Orchestrator


async def main():
    """
    主程序入口

    完整的交互流程:
    1. 创建 Orchestrator（协调器）
    2. 循环接收用户输入
    3. 调用协调器处理请求
    4. 显示结果
    """
    # 第一步：创建协调器
    # 协调器会初始化所有 Agent
    orchestrator = Orchestrator()

    # 第二步：进入交互循环
    while True:
        # 获取用户输入
        user_input = input("你需要什么帮助？(输入 'quit' 退出) ")

        # 检查是否退出
        if user_input.lower() in ["quit", "exit", "q"]:
            break

        # 第三步：调用协调器处理请求
        # process_request() 是异步方法，需要用 await
        result = await orchestrator.process_request(user_input)

        # 第四步：显示结果
        print(f"\n代理: {result['agent']}")
        print(f"结果:\n{result['result']['output']}\n")


# ========== 程序启动 ==========
if __name__ == "__main__":
    # 使用 asyncio 运行异步主函数
    asyncio.run(main())

