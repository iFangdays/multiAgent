
"""
代码执行工具
============

这个模块定义了一个 LangChain Tool，用于执行 Python 代码。

什么是 Tool？
- Tool 是 Agent 可以使用的"能力"或"技能"
- Agent 可以根据需要决定是否调用 Tool
- Tool 的执行结果会返回给 Agent，帮助 Agent 完成任务

LangChain Tool 的核心概念:
- @tool 装饰器：将一个函数变成 LangChain Tool
- 函数文档字符串：作为 Tool 的描述，告诉 Agent 这个 Tool 是做什么的
- 参数类型提示：告诉 Agent 需要传入什么参数

安全警告:
执行用户输入的代码是危险的！只在受信任的环境中使用。
"""

from langchain_core.tools import tool


@tool
def execute_python_code(code: str) -> str:
    """
    执行 Python 代码并返回结果（警告：请谨慎使用）

    这是一个 LangChain Tool，Agent 可以调用它来执行 Python 代码。

    工作原理:
    1. 接收一段 Python 代码字符串
    2. 使用 exec() 执行代码
    3. 捕获标准输出（print 的内容）
    4. 返回输出结果

    参数:
        code: 要执行的 Python 代码字符串

    返回:
        str: 代码执行的输出结果，或错误信息

    使用示例:
        >>> execute_python_code("print('Hello, World!')")
        'Hello, World!'
    """
    try:
        import io
        import contextlib

        # 创建一个 StringIO 对象来捕获标准输出
        # StringIO 就像是一个"虚拟文件"，可以在内存中读写
        output = io.StringIO()

        # 使用 contextlib.redirect_stdout 重定向标准输出
        # 这样 print() 的内容就会被写入到 output 中，而不是打印到终端
        with contextlib.redirect_stdout(output):
            # 执行用户的代码
            # 注意：exec() 会执行任何 Python 代码，有安全风险！
            exec(code)

        # 获取捕获到的输出并返回
        return output.getvalue()

    except Exception as e:
        # 如果执行出错，返回错误信息
        # 这样 Agent 就能知道代码哪里出错了
        return f"Error executing code: {str(e)}"

