
# 🤖 Multi-Model AI Chat

A local multi-model AI chat application built with Python,
Streamlit, PyTorch and Hugging Face Transformers.

Developed as part of the HAMK AI Expert training program.

## Features

- Browser-based chat interface
- Two selectable local language models
- Session-based conversation history
- Clear chat functionality
- Error handling
- CPU-based inference
- No paid API keys required

## Supported AI Models

- Qwen2.5-0.5B-Instruct
- SmolLM2-360M-Instruct

## Technologies

- Python 3.14
- Streamlit
- PyTorch
- Hugging Face Transformers

## Screenshot

![Multi-Model AI Chat](screenshot.png)

## Installation

Clone the repository:

```bash
git clone https://github.com/Popeye822/multi-model-ai-chat.git
cd multi-model-ai-chat
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows (Git Bash):

```bash
source .venv/Scripts/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

```bash
python -m streamlit run app.py
```

Open http://localhost:8501 in your browser.

The AI models are downloaded automatically on first use.

## Testing

Both language models were successfully tested locally.

## Limitations

- CPU inference may be slower than GPU inference.
- Small language models may produce inaccurate answers.
- Responses are limited to 100 generated tokens.
- An internet connection is required for the initial model download.
- External AI API error handling has not been tested,
  as the application uses local language models.

## License

MIT License

## Author

Kalle Sepponen

HAMK AI Expert Training – 2026
