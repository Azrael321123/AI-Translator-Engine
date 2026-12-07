
# AI Translator Engine

Our own open-source multilingual translation engine.

## About

AI Translator Engine is a translation API built with Python and FastAPI.

It uses the Facebook M2M100 418M multilingual translation model.

The project aims to provide a public translation service without depending on paid translation APIs.

## Features

- Multilingual text translation
- Georgian language support
- Direct translation between supported languages
- REST API
- FastAPI documentation
- Docker deployment
- CPU inference support

## AI Model

Model: `facebook/m2m100_418M`

Model license: MIT

Model page:
https://huggingface.co/facebook/m2m100_418M

The model supports 101 languages. This project currently exposes the language codes listed in `engine.py`.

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

## Run locally

Start the API:

```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

The first translation request downloads the model files. An internet connection is required for the initial download.

## API Documentation

After starting the server, open:

http://localhost:8000/docs

## Available endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API information |
| GET | `/health` | Health check |
| GET | `/languages` | Supported languages |
| POST | `/translate` | Translate text |

## Translation example

Request:

```json
{
  "text": "Hello, how are you?",
  "source": "en",
  "target": "ka"
}
```

Endpoint:

```text
POST /translate
```

## Technology

- Python
- PyTorch
- Hugging Face Transformers
- M2M100
- FastAPI
- Docker

## Project status

Development in progress.

Our goal is to build a reliable, public multilingual translation platform.

## License

The project source code is released under the MIT License.

The M2M100 model has its own MIT license and attribution requirements.
