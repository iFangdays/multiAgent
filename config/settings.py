
"""
配置管理模块
============

这个模块负责从环境变量中加载配置信息，
并提供给项目的其他模块使用。

为什么需要配置模块？
1. 安全：敏感信息（API Key）不写在代码里
2. 灵活：不同环境（开发/生产）可以用不同配置
3. 方便：修改配置不需要改代码

使用方法：
    from config.settings import VOLCANO_API_KEY, VOLCANO_MODEL
"""

import os
from dotenv import load_dotenv

# ========== 加载 .env 文件 ==========
# 这会从项目根目录的 .env 文件中读取环境变量
# 如果没有 .env 文件，也不会报错，会继续使用系统环境变量
load_dotenv()


# ========== 火山引擎配置 ==========
# 这些配置用于连接火山引擎的 API
# API Key：身份认证，相当于密码
VOLCANO_API_KEY = os.getenv("VOLCANO_API_KEY")

# API Base URL：API 服务的地址
# 默认值：https://ark.cn-beijing.volces.com/api/v3
VOLCANO_BASE_URL = os.getenv("VOLCANO_BASE_URL", "https://ark.cn-beijing.volces.com/api/v3")

# 模型名称：火山引擎的接入点 ID
# 格式通常是：ep-20241203154359-7jvzj
VOLCANO_MODEL = os.getenv("VOLCANO_MODEL", "ep-20241203154359-7jvzj")


# ========== 可选配置 ==========
# Tavily API Key：用于联网搜索（可选功能）
# 如果有这个 Key，Agent 就可以搜索互联网获取最新信息
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

