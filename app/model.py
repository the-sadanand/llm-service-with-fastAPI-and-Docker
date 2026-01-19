import os
import threading

_model = None
_model_lock = threading.Lock()

def get_model():
    global _model

    # ✅ Do NOT load model during tests
    if os.getenv("TESTING") == "true":
        return None

    with _model_lock:
        if _model is None:
            # ✅ Lazy import (THIS IS THE FIX)
            from transformers import pipeline

            _model = pipeline(
                "text-generation",
                model=os.getenv("MODEL_NAME", "distilgpt2")
            )

    return _model
