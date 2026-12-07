
# AI Translator Engine 🌍

AI-powered multilingual translation engine using Facebook NLLB-200.

## Features

- Multilingual translation
- Georgian language support
- English, Russian, German, French and many more
- REST API powered by FastAPI
- CPU support
- Docker deployment
- Automatic API documentation

## Technology

- Python 3.12
- FastAPI
- PyTorch
- Hugging Face Transformers
- NLLB-200 Distilled 600M

## Installation

Clone the repository:

```bash
git clone https://github.com/Azrael321123/AI-Translator-Engine.git
cd AI-Translator-Engine
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the API

```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

Open API documentation:

http://localhost:8000/docs

## Translation Example

POST `/translate`

```json
{
  "text": "Hello, how are you?",
  "source": "en",
  "target": "ka"
}
```

## Supported Language Codes

- en — English
- ka — Georgian
- ru — Russian
- de — German
- fr — French
- es — Spanish
- tr — Turkish

## Model License

This project uses Facebook NLLB-200 Distilled 600M.

Model license: CC-BY-NC 4.0.

Please review the model license before commercial use.

## Author

AI Translator Engine

GitHub:
https://github.com/Azrael321123/AI-Translator-Engine
