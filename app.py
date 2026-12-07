
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from contextlib import asynccontextmanager

from engine import translate_text, get_supported_languages


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("AI Translator Engine API started!")
    yield
    print("AI Translator Engine API stopped.")


app = FastAPI(
    title="AI Translator Engine",
    description="AI-powered multilingual translation API",
    version="1.0.0",
    lifespan=lifespan
)

# სხვა პროგრამებთან დაკავშირება
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


class TranslationRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=1,
        max_length=10000
    )
    source: str = Field(..., min_length=1)
    target: str = Field(..., min_length=1)


class TranslationResponse(BaseModel):
    original_text: str
    translated_text: str
    source_language: str
    target_language: str


@app.get("/")
def home():
    return {
        "name": "AI Translator Engine",
        "status": "online",
        "version": "1.0.0",
        "documentation": "/docs"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/languages")
def languages():
    return {
        "languages": get_supported_languages()
    }


@app.post("/translate", response_model=TranslationResponse)
def translate(request: TranslationRequest):

    try:
        result = translate_text(
            request.text,
            request.source,
            request.target
        )

        return TranslationResponse(
            original_text=request.text,
            translated_text=result,
            source_language=request.source,
            target_language=request.target
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Translation error: {str(error)}"
        )

