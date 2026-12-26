import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

DEFAULT_MODELS = ["gemini-4-hydrogen", "gemini-3.5-flash-lite"]


def get_client() -> genai.Client:
    if not os.getenv("GEMINI_API_KEY"):
        raise RuntimeError("GEMINI_API_KEY is missing from environment or .env")
    return genai.Client()


def create_interaction_with_fallback(
    input_text: str,
    models: list[str] | None = None,
    response_format: dict | None = None,
):
    client = get_client()
    candidates = models or DEFAULT_MODELS
    last_error: Exception | None = None

    for model_name in candidates:
        try:
            kwargs = {"model": model_name, "input": input_text}
            if response_format is not None:
                kwargs["response_format"] = response_format
            return client.interactions.create(**kwargs)
        except Exception as exc:
            last_error = exc
            print(f"[warn] {model_name} failed ({type(exc).__name__}); trying next fallback.")

    raise RuntimeError(f"All models failed: {last_error}") from last_error
