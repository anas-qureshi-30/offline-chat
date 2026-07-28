"""
Configuration and model registry for offline-chat-cli.

All inference happens locally via llama.cpp (through llama-cpp-python).
No API keys, no network calls at chat time — the only network access
this tool ever makes is a ONE-TIME download of the model weights the
first time you use a given model (from Hugging Face). After that,
everything runs 100% offline.
"""

import os
from pathlib import Path

# Where model files and chat history are cached.
APP_DIR = Path(os.environ.get("OFFLINE_CHAT_HOME", Path.home() / ".offline_chat"))
MODELS_DIR = APP_DIR / "models"
HISTORY_DIR = APP_DIR / "history"

MODELS_DIR.mkdir(parents=True, exist_ok=True)
HISTORY_DIR.mkdir(parents=True, exist_ok=True)

# A small registry of known-good, fully open, free GGUF chat models.
# "repo_id" + "filename" map directly to a Hugging Face hub file.
# Pick small models by default so this works even on modest laptops (CPU only).
MODEL_REGISTRY = {
    "qwen2.5-0.5b": {
        "repo_id": "Qwen/Qwen2.5-0.5B-Instruct-GGUF",
        "filename": "qwen2.5-0.5b-instruct-q4_k_m.gguf",
        "description": "Fastest / smallest (~0.5B params, ~490MB). Good for quick replies, weaker reasoning.",
    },
    "qwen2.5-1.5b": {
        "repo_id": "Qwen/Qwen2.5-1.5B-Instruct-GGUF",
        "filename": "qwen2.5-1.5b-instruct-q4_k_m.gguf",
        "description": "Balanced default (~1.5B params, ~1GB). Good speed/quality tradeoff on CPU.",
    },
    "qwen2.5-3b": {
        "repo_id": "Qwen/Qwen2.5-3B-Instruct-GGUF",
        "filename": "qwen2.5-3b-instruct-q4_k_m.gguf",
        "description": "Better quality (~3B params, ~2GB). Needs a reasonably modern CPU/GPU.",
    },
    "llama-3.2-1b": {
        "repo_id": "bartowski/Llama-3.2-1B-Instruct-GGUF",
        "filename": "Llama-3.2-1B-Instruct-Q4_K_M.gguf",
        "description": "Meta's small Llama 3.2 model (~1B params, ~800MB).",
    },
}

DEFAULT_MODEL_KEY = "qwen2.5-1.5b"

DEFAULT_SYSTEM_PROMPT = (
    "You are a helpful, concise personal assistant running entirely offline "
    "on the user's own computer. Be direct and friendly."
)
