from llm.client import llm
from tools.registry import TOOLS

MAX_STEPS = 5


def autonomous_agent(task: str):

    history = ""
    observation = ""

    for step in range(MAX_STEPS):

        prompt = f"""
You are an AI assistant for industrial decision support.

Goal:
{task}

IMPORTANT:
If the task requires factual or up-to-date information,
you MUST use tools instead of relying on memory.

Available tools:
{list(TOOLS.keys())}

Previous actions:
{history}

Last observation:
{observation}

Respond in ONE of these formats:

TOOL: <tool_name>
INPUT: <tool input>

OR

FINAL: <professional report based ONLY on observations>
"""

        response = llm.invoke(prompt).content.strip()

        # -------------------------
        # FINAL ANSWER
        # -------------------------
        if response.startswith("FINAL:"):
            return response.replace("FINAL:", "").strip()

        # -------------------------
        # TOOL CALL
        # -------------------------
        if response.startswith("TOOL:"):

            try:
                action = response.split("TOOL:")[1].split("\n")[0].strip()
                tool_input = response.split("INPUT:")[1].strip()

                if action not in TOOLS:
                    observation = f"Unknown tool: {action}"
                    continue

                result = TOOLS[action](tool_input)

                observation = result
                history += f"\nStep {step+1}: Used {action} with input: {tool_input}"

            except Exception as e:
                observation = str(e)

        else:
            observation = "Invalid format."

    # -------------------------
    # FALLBACK
    # -------------------------

    fallback_prompt = f"""
Provide a concise professional answer to:

{task}
"""

    return llm.invoke(fallback_prompt).content.strip()
