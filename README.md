# CodeMate — Local AI Coding Assistant

A local coding assistant built with **Ollama**, **Qwen2.5-Coder**, and **Gradio**.
It can generate code, explain programming concepts, and help debug errors.
The Gradio interface binds to `127.0.0.1` and public sharing is disabled.

## 1. Install Ollama

Download and install Ollama for your operating system:

<https://ollama.com/download>

Start Ollama. On many desktop installations it runs automatically. If needed, open a terminal and run:

```bash
ollama serve
```

Keep Ollama running while you use the app.

## 2. Download the model

This project uses `qwen2.5-coder:3b`:

```bash
ollama pull qwen2.5-coder:3b
```

Check that it is available:

```bash
ollama list
```

The model is downloaded once and then runs locally.

## 3. Set up the Python project

Python 3.10 or newer is recommended.

From the project root, create and activate a virtual environment.

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 4. Run the application

From the project root:

```bash
python app/main.py
```

Open the local Gradio address shown in the terminal:

<http://127.0.0.1:7860>

To stop the app, press `Ctrl+C` in the terminal.

## 5. Try a function-generation prompt

Paste this prompt into CodeMate:

> Write a Python function called `is_palindrome` that accepts a string and
> returns `True` if it reads the same forward and backward, ignoring spaces,
> punctuation, and capitalization. Include type hints, a docstring, and three
> example calls.

The assistant should return a Python function and explain how it works.

## 6. Optional model configuration

The default model is `qwen2.5-coder:3b`. You can choose another model already
installed in Ollama by setting `OLLAMA_MODEL`.

**Windows PowerShell:**

```powershell
$env:OLLAMA_MODEL = "qwen2.5-coder:3b"
python app/main.py
```

**macOS / Linux:**

```bash
OLLAMA_MODEL=qwen2.5-coder:3b python app/main.py
```

If Ollama is running at a different local address, set `OLLAMA_HOST` too.
The default is `http://127.0.0.1:11434`.

## Project structure

```text
local_ai_coding_assistant/
├── app/
│   └── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Troubleshooting

- **Connection refused:** Start Ollama and check that it is listening at
  `http://127.0.0.1:11434`.
- **Model not found:** Run `ollama pull qwen2.5-coder:3b`.
- **Slow first response:** The first model load can take longer, especially
  on computers with limited memory.
- **Port already in use:** Set a different port, for example
  `PORT=7861 python app/main.py` (PowerShell:
  `$env:PORT="7861"`).

## GitHub submission

1. Create a new **public** repository on GitHub named
   `local-ai-coding-assistant`.
2. In this project folder, run:

   ```bash
   git init
   git add .
   git commit -m "Build local AI coding assistant"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/local-ai-coding-assistant.git
   git push -u origin main
   ```

3. Replace `YOUR-USERNAME` with your GitHub username.
4. Submit the public repository URL.

## Screenshot deliverable

After the app is running, send the sample function-generation prompt from
section 5 and wait for the model's answer. Take a screenshot showing both
the prompt and the generated function in the Gradio interface. Include that
screenshot in your assignment submission (for example, save it as
`screenshot.png` in this project folder).

**Important:** The screenshot must come from your running app and a real
response from your locally installed model. It is not fabricated or included
in this starter project.
