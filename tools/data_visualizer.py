
from langchain_core.tools import tool


@tool
def create_data_visualization(data: str, chart_type: str = "line") -> str:
    """Create a simple data visualization (returns description, actual plotting would save to file)."""
    try:
        return f"Created {chart_type} chart from data: {data[:100]}..."
    except Exception as e:
        return f"Error creating visualization: {str(e)}"
