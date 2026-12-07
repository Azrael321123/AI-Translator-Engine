
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware
from fastapi.responses import JSONResponse

from engine import (
    translate_text,
    get_supported_languages
)

app = FastAPI(
    title="AI Translator Engine",
    description="ჩვენი მრავალენოვანი მთარგმნელი API",
    version="1.0.0"
)

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)


@app.exception_handler(RateLimitExceeded)
async def rate_limit_handler(
    request: Request,
    exc: RateLimitExceeded
):
    return JSONResponse(
        status_code=429,
        content={
            "success": False,
            "detail": "ძალიან ბევრი მოთხოვნა. სცადეთ მოგვიანებით."
        }
    )


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


class TranslationRequest(BaseModel):
    text: str = Field(min_length=1, max_length=10000)
    source: str = Field(min_length=2, max_length=10)
    target: str = Field(min_length=2, max_length=10)


@app.get("/")
def home():
    return {
        "name": "AI Translator Engine",
        "version": "1.0.0",
        "status": "online",
        "message": "ჩვენი მთარგმნელი ძრავა მუშაობს!"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/languages")
def languages():
    supported = get_supported_languages()

    return {
        "count": len(supported),
        "languages": supported
    }


@app.post("/translate")
@limiter.limit("10/minute")
def translate(
    request: Request,
    data: TranslationRequest
):
    try:
        result = translate_text(
            data.text,
            data.source,
            data.target
        )

        return {
            "success": True,
            "source": data.source,
            "target": data.target,
            "original_text": data.text,
            "translated_text": result
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="თარგმნისას შეცდომა მოხდა."
        )

