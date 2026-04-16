
"""
共享内存模块
============

这个模块提供了多 Agent 系统的会话记忆功能。

什么是会话记忆？
- 就像人类的短期记忆，记住之前的对话内容
- 让 Agent 能够参考之前的对话，做出连贯的回应
- 不同的会话（session）有不同的记忆，互不干扰

核心概念:
1. Session（会话）：一次独立的对话过程
2. Chat History（对话历史）：会话中的所有消息
3. Session ID（会话ID）：标识一个会话的唯一标识符

这个模块在简单版本中没有被直接使用，
但在更复杂的多 Agent 系统中会很有用。
"""

from langchain_core.chat_history import BaseChatMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory


class SharedMemory:
    """
    共享内存类

    管理多个会话的对话历史，让多个 Agent 可以共享记忆。

    属性:
        sessions: 会话字典，key 是 session_id，value 是 ChatMessageHistory 对象
    """

    def __init__(self):
        """
        初始化共享内存

        创建一个空的会话字典。
        """
        # 使用字典存储所有会话
        # 格式: {session_id: ChatMessageHistory}
        self.sessions = {}

    def get_session_history(self, session_id: str) -> BaseChatMessageHistory:
        """
        获取指定会话的对话历史

        如果会话不存在，会自动创建一个新的空会话。

        参数:
            session_id: 会话 ID（字符串，可以是用户ID、会话名称等）

        返回:
            ChatMessageHistory: 对话历史对象

        使用示例:
            >>> memory = SharedMemory()
            >>> history = memory.get_session_history("user_123")
            >>> history.add_user_message("你好")
            >>> history.add_ai_message("你好！有什么可以帮你的？")
        """
        # 检查会话是否存在
        if session_id not in self.sessions:
            # 如果不存在，创建一个新的 ChatMessageHistory
            self.sessions[session_id] = ChatMessageHistory()

        # 返回对话历史对象
        return self.sessions[session_id]

    def clear_session(self, session_id: str):
        """
        清除指定会话的记忆

        当用户想重新开始对话时，可以调用这个方法。

        参数:
            session_id: 要清除的会话 ID
        """
        # 检查会话是否存在
        if session_id in self.sessions:
            # 从字典中删除该会话
            del self.sessions[session_id]

