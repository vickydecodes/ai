import json
from pathlib import Path

OUTPUT_PATH = Path(__file__).resolve().parent.parent / "lc" / "output.md"


def write_output_md(messages) -> Path:
    lines = ["# Agent run", ""]

    for i, msg in enumerate(messages, start=1):
        lines.append(f"## {i}. {msg.type.title()} message")
        lines.append("")

        # the model's tool requests (only AI messages have these)
        for call in getattr(msg, "tool_calls", None) or []:
            lines.append(f"**Tool call:** `{call['name']}`")
            lines.append("")
            lines.append("```json")
            lines.append(json.dumps(call["args"], indent=2))
            lines.append("```")
            lines.append("")

        if msg.content:
            lines.append(str(msg.content))
            lines.append("")

    OUTPUT_PATH.write_text("\n".join(lines), encoding="utf-8")
    return OUTPUT_PATH