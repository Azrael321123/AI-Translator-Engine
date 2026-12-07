
import threading
import torch
from transformers import M2M100ForConditionalGeneration, M2M100Tokenizer

MODEL_NAME = "facebook/m2m100_418M"
DEVICE = torch.device("cpu")

LANGUAGES = {
    "af": "Afrikaans",
    "am": "Amharic",
    "ar": "Arabic",
    "az": "Azerbaijani",
    "bg": "Bulgarian",
    "bn": "Bengali",
    "ca": "Catalan",
    "cs": "Czech",
    "da": "Danish",
    "de": "German",
    "el": "Greek",
    "en": "English",
    "es": "Spanish",
    "et": "Estonian",
    "fa": "Persian",
    "fi": "Finnish",
    "fr": "French",
    "ga": "Irish",
    "gu": "Gujarati",
    "he": "Hebrew",
    "hi": "Hindi",
    "hr": "Croatian",
    "hu": "Hungarian",
    "hy": "Armenian",
    "id": "Indonesian",
    "it": "Italian",
    "ja": "Japanese",
    "ka": "Georgian",
    "kk": "Kazakh",
    "km": "Khmer",
    "ko": "Korean",
    "lt": "Lithuanian",
    "lv": "Latvian",
    "mk": "Macedonian",
    "ml": "Malayalam",
    "mn": "Mongolian",
    "mr": "Marathi",
    "ms": "Malay",
    "my": "Burmese",
    "ne": "Nepali",
    "nl": "Dutch",
    "no": "Norwegian",
    "pl": "Polish",
    "ps": "Pashto",
    "pt": "Portuguese",
    "ro": "Romanian",
    "ru": "Russian",
    "si": "Sinhala",
    "sk": "Slovak",
    "sl": "Slovenian",
    "sq": "Albanian",
    "sr": "Serbian",
    "sv": "Swedish",
    "sw": "Swahili",
    "ta": "Tamil",
    "th": "Thai",
    "tl": "Tagalog",
    "tr": "Turkish",
    "uk": "Ukrainian",
    "ur": "Urdu",
    "uz": "Uzbek",
    "vi": "Vietnamese",
    "zh": "Chinese",
}

_tokenizer = None
_model = None

_model_lock = threading.RLock()


def normalize_language(language):
    if not language:
        raise ValueError("ენა მითითებული არ არის.")

    code = language.strip().lower()

    if code in LANGUAGES:
        return code

    for lang_code, lang_name in LANGUAGES.items():
        if lang_name.lower() == code:
            return lang_code

    raise ValueError(f"ენა მხარდაჭერილი არ არის: {language}")


def load_model():
    global _tokenizer, _model

    if _model is not None and _tokenizer is not None:
        return _tokenizer, _model

    with _model_lock:
        if _model is None or _tokenizer is None:
            print("იტვირთება M2M100 მთარგმნელი მოდელი...")

            _tokenizer = M2M100Tokenizer.from_pretrained(
                MODEL_NAME
            )

            _model = M2M100ForConditionalGeneration.from_pretrained(
                MODEL_NAME
            )

            _model.to(DEVICE)
            _model.eval()

            print("მოდელი წარმატებით ჩაიტვირთა!")

    return _tokenizer, _model


def translate_chunk(text, source_code, target_code):
    tokenizer, model = load_model()

    tokenizer.src_lang = source_code

    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        max_length=512
    )

    inputs = {
        key: value.to(DEVICE)
        for key, value in inputs.items()
    }

    with torch.inference_mode():
        generated = model.generate(
            **inputs,
            forced_bos_token_id=tokenizer.get_lang_id(
                target_code
            ),
            max_new_tokens=512,
            num_beams=4
        )

    return tokenizer.batch_decode(
        generated,
        skip_special_tokens=True
    )[0]


def translate_text(text, source_lang, target_lang):
    if not isinstance(text, str):
        raise ValueError("ტექსტი უნდა იყოს სტრიქონი.")

    text = text.strip()

    if not text:
        return ""

    source_code = normalize_language(source_lang)
    target_code = normalize_language(target_lang)

    if source_code == target_code:
        return text

    tokenizer, model = load_model()

    with _model_lock:
        tokenizer.src_lang = source_code

        token_ids = tokenizer(
            text,
            add_special_tokens=False
        )["input_ids"]

        chunks = [
            token_ids[i:i + 350]
            for i in range(0, len(token_ids), 350)
        ]

        results = []

        for chunk in chunks:
            chunk_text = tokenizer.decode(
                chunk,
                skip_special_tokens=True
            )

            if not chunk_text.strip():
                continue

            translated = translate_chunk(
                chunk_text,
                source_code,
                target_code
            )

            results.append(translated)

        return " ".join(results)


def get_supported_languages():
    return LANGUAGES.copy()

