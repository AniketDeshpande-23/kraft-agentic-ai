import matplotlib.pyplot as plt
import uuid
from pathlib import Path

OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)


def create_bar_chart(data_str: str) -> str:
    """
    Input format:
    label1:value1,label2:value2
    """

    try:
        pairs = [item.split(":") for item in data_str.split(",")]

        labels = [p[0].strip() for p in pairs]
        values = [float(p[1]) for p in pairs]

        filename = OUTPUT_DIR / f"chart_{uuid.uuid4().hex}.png"

        plt.figure()
        plt.bar(labels, values)
        plt.title("Generated Chart")
        plt.savefig(filename)
        plt.close()

        return f"Chart saved at {filename}"

    except Exception as e:
        return str(e)
