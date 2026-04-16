
from langchain_core.tools import tool
from config.settings import TAVILY_API_KEY


@tool
def web_search(query: str) -> str:
    """Search the web for information (currently requires Tavily API key)."""
    if not TAVILY_API_KEY:
        return "抱歉，当前未配置 Tavily API 密钥，无法进行联网搜索。你可以继续使用其他功能，或者在 .env 文件中配置 TAVILY_API_KEY。"
    try:
        from langchain_community.tools.tavily_search import TavilySearchResults
        search = TavilySearchResults(api_key=TAVILY_API_KEY, max_results=3)
        results = search.invoke(query)
        return "\n".join([f"[{i+1}] {res['title']}: {res['content']}" for i, res in enumerate(results)])
    except Exception as e:
        return f"搜索出错: {str(e)}"
