from .web_search import web_search
from .fetch_page import fetch_page
from .python_exec import execute_python
from .filesystem import save_file
from .chart_generator import create_bar_chart

TOOLS = {
    "web_search": web_search,
    "fetch_page": fetch_page,
    "python_exec": execute_python,
    "save_file": save_file,
    "create_bar_chart": create_bar_chart,
}
