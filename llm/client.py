# Backward-compat shim — new code should import from llm.router directly
from llm.router import get_reasoning_llm

llm = get_reasoning_llm()
