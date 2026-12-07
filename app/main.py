"""Local Coding AI Assistant — Gradio 6 + Ollama."""

import os
from typing import Iterator

import gradio as gr
import ollama

MODEL_NAME = os.getenv("OLLAMA_MODEL", "qwen2.5-coder:3b")
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://127.0.0.1:11434")

# The Ollama Python library accepts the server URL on the Client,
# not as a keyword argument to Client.chat().
ollama_client = ollama.Client(host=OLLAMA_HOST)

SYSTEM_PROMPT = """You are CodeMate, a helpful coding assistant running locally.
Your job is to help users write, understand, debug, and improve code.

Guidelines:
- Prefer correct, runnable solutions over vague advice.
- When asked to generate code, provide a complete function or program.
- Explain important design choices briefly.
- Point out assumptions and ask for missing requirements when necessary.
- For debugging, identify the likely cause before presenting a fix.
- Use Markdown code fences with the correct language.
- Never claim that code was executed or tested unless it actually was.
- Keep responses focused and beginner-friendly.
"""


def content_to_text(content) -> str:
    """Handle both plain-text and Gradio 6 structured message content."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict) and block.get("type") == "text":
                parts.append(block.get("text", ""))
        return "\n".join(part for part in parts if part)
    return ""


def stream_reply(message: str, history: list[dict]) -> Iterator[str]:
    """Stream a response from the locally running Ollama model."""
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    for item in history or []:
        role = item.get("role")
        content = content_to_text(item.get("content"))
        if role in {"user", "assistant"} and content:
            messages.append({"role": role, "content": content})

    messages.append({"role": "user", "content": message})

    try:
        response_stream = ollama_client.chat(
            model=MODEL_NAME,
            messages=messages,
            stream=True,
        )
        answer = ""
        for chunk in response_stream:
            piece = chunk.get("message", {}).get("content", "")
            if piece:
                answer += piece
                yield answer
    except ollama.ResponseError as exc:
        yield (
            f"**Ollama model error:** {exc}\n\n"
            f"Make sure the model is installed with:\n"
            f"`ollama pull {MODEL_NAME}`"
        )
    except Exception as exc:
        yield (
            "**Could not connect to Ollama or run the model.**\n\n"
            "1. Make sure the Ollama app is running.\n"
            f"2. Pull the model using `ollama pull {MODEL_NAME}`.\n"
            f"3. Check that Ollama is listening at `{OLLAMA_HOST}`.\n\n"
            f"Technical detail: `{type(exc).__name__}: {exc}`"
        )


def build_app() -> gr.Blocks:
    with gr.Blocks(title="CodeMate — Local AI Coding Assistant") as demo:
        gr.Markdown(
            """
            # 💻 CodeMate — Local AI Coding Assistant
            Ask questions, generate Python functions, explain code, or debug errors.
            **Private by design:** prompts are sent to your local Ollama server.
            """
        )
        gr.Markdown(
            f"**Model:** `{MODEL_NAME}`  ·  **Runtime:** Ollama  ·  **Interface:** Gradio"
        )
        gr.ChatInterface(
            fn=stream_reply,
            chatbot=gr.Chatbot(
                height=480,
                placeholder="Your coding conversation will appear here.",
            ),
            textbox=gr.Textbox(
                placeholder=(
                    "Example: Write a Python function that checks whether "
                    "a string is a palindrome."
                ),
                lines=2,
                max_lines=6,
            ),
            title="Chat with CodeMate",
            description=(
                "Try asking it to generate a function, explain a concept, "
                "or fix a Python traceback."
            ),
            examples=[
                "Write a Python function that checks whether a string is a palindrome.",
                "Create a function that finds the largest number in a list without using max().",
                "Explain the difference between a list and a tuple in Python.",
                "Debug this code: for i in range(5) print(i)",
            ],
            save_history=True,
        )
        gr.Markdown(
            "---\n"
            "Runs on your machine with Ollama. Do not enter secrets into prompts."
        )
    return demo


if __name__ == "__main__":
    app = build_app()
    app.launch(
        server_name="127.0.0.1",
        server_port=int(os.getenv("PORT", "7860")),
        share=False,
    )
