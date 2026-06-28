# OpenAI Chat Completions Python Tutorial

A small Python tutorial project for common OpenAI Chat Completions API patterns.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Edit `.env` and add your `OPENAI_API_KEY`.

## Run

The simplest entry point is:

```bash
python chat_completion.py "Write a one-sentence hello from Python."
```

Use a different model:

```bash
python chat_completion.py --model gpt-4o-mini "Explain Docker in one paragraph."
```

## Tutorial Examples

Each example is standalone and focuses on one common pattern.

### 1. Basic Prompt

```bash
python examples/01_basic_prompt.py "Explain Kubernetes services."
```

Shows the smallest useful `client.chat.completions.create(...)` request.

### 2. Developer Instructions

```bash
python examples/02_developer_instructions.py "Explain Kubernetes ingress."
```

Shows how a `developer` message controls style, tone, and output format.

### 3. Conversation History

```bash
python examples/03_conversation_history.py
```

Shows how to pass earlier `user` and `assistant` messages so the model has
conversation context.

### 4. Streaming

```bash
python examples/04_streaming.py "Write a short debugging checklist."
```

Shows `stream=True` and prints tokens as they arrive.

### 5. Structured JSON

```bash
python examples/05_structured_json.py "Create a three-step study plan for Helm."
```

Shows `response_format` with a strict JSON schema.

### 6. Function Calling

```bash
python examples/06_function_calling.py "What is the status of the backend service?"
```

Shows how the model can request a tool call, how Python runs the local function,
and how the tool result is sent back for a final answer.

## What The Basic Script Does

1. Loads `.env` if it exists.
2. Reads your prompt and optional model from command-line arguments.
3. Creates an OpenAI client.
4. Calls `client.chat.completions.create(...)`.
5. Prints the assistant message.

The script uses:

```python
client.chat.completions.create(...)
```

OpenAI docs: https://platform.openai.com/docs/api-reference/chat/create-chat-completion
