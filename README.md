# Small-Business Assistant

A beginner-friendly command-line assistant built with LangChain. It helps small-business owners with practical tasks such as marketing, customer communication, pricing, operations, and market research. Choose Claude, OpenAI, or Google Gemini in `.env`; the assistant can search DuckDuckGo or Wikipedia when useful, gives prioritized next steps, and saves each generated answer to a file.

## Requirements

- Python 3.10 or newer
- An API key and available API credits for the model provider you choose

## Setup

1. Open a terminal in the project directory.
2. Create and activate a virtual environment:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. Install the project dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

4. Create your local `.env` file by copying the example:

   ```powershell
   Copy-Item .env.example .env
   ```

   Open `.env`, choose a provider, and add that provider's API key:

   | Provider | `LLM_PROVIDER` value | API key variable | Default model |
   | --- | --- | --- | --- |
   | Claude | `claude` | `ANTHROPIC_API_KEY` | Claude Sonnet 5.5 |
   | ChatGPT (OpenAI) | `chatgpt` | `OPENAI_API_KEY` | GPT-5.4 mini |
   | Gemini | `gemini` | `GOOGLE_API_KEY` | Gemini 4 Hydrogen |

   For example, to use ChatGPT, set `LLM_PROVIDER=chatgpt` and add your key to `OPENAI_API_KEY`. You only need the key for the provider you select. Keep keys private: `.env` is ignored by Git, while `.env.example` contains placeholders and is safe to upload. API usage may cost money; check your provider's current pricing.

## Run

```powershell
python main.py
```

Describe a small-business task when prompted, such as improving a product description or researching competitors. The chatbot prints a structured answer and saves the generated text to `generated_output.txt` in the project directory.

## Response format

The answer is parsed into a `BusinessAssistantResponse` with these fields:

- `topic`: the business topic
- `summary`: a concise answer to the task
- `recommended_actions`: practical next steps to try
- `sources`: sources consulted for the answer
- `tools_used`: search tools actually used

The available tools are DuckDuckGo Search and Wikipedia. The chatbot can use them for current market questions; treat generated suggestions as a starting point and verify important business, legal, or financial decisions with reliable sources.

## Project files

- `main.py`: configures the model, prompt, agent, and command-line interaction.
- `tool.py`: creates the search tools and provides the `save_output()` helper.
- `requirements.txt`: lists the Python dependencies.
