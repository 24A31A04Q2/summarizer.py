import os
import sys
from anthropic import Anthropic

client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))


def summarize(text: str, style: str = "concise") -> str:
    prompt = f"""Summarize the following text in a {style} way.
Use bullet points for key ideas. Keep it short and clear.

TEXT:
{text}
"""
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=500,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.content[0].text


def main():
    if len(sys.argv) > 1:
        # Read from a file passed as argument
        filepath = sys.argv[1]
        if not os.path.exists(filepath):
            print(f"File not found: {filepath}")
            return
        with open(filepath, "r", encoding="utf-8") as f:
            text = f.read()
    else:
        # No file given -> ask user to paste text
        print("Paste your text below, then press Enter twice to finish:\n")
        lines = []
        while True:
            line = input()
            if line == "":
                break
            lines.append(line)
        text = "\n".join(lines)

    if not text.strip():
        print("No text provided.")
        return

    print("\nSummarizing...\n")
    summary = summarize(text)
    print("--- SUMMARY ---")
    print(summary)


if __name__ == "__main__":
    main()