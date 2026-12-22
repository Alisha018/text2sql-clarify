
import os
import ollama

MODEL = os.getenv("MODEL", "qwen2.5:3b")


def chat(messages, json_schema=None):
    response = ollama.chat(
        model=MODEL,
        messages=messages,
        format=json_schema,
        options={"temperature": 0},
    )
    return response["message"]["content"]


if __name__ == "__main__":
    print(chat([
        {"role": "user", "content": "Say hello in 5 words."}
    ]))
