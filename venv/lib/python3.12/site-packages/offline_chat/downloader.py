"""
Handles the one-time download of GGUF model weights from Hugging Face.
After the file exists locally, no network access is needed to chat.
"""

import sys
from pathlib import Path

from .config import MODELS_DIR, MODEL_REGISTRY


def resolve_model_path(model_key: str) -> Path:
    """
    Ensure the model weights for `model_key` exist locally, downloading
    them if needed. Returns the local file path.
    """
    if model_key not in MODEL_REGISTRY:
        known = ", ".join(MODEL_REGISTRY.keys())
        raise SystemExit(
            f"Unknown model '{model_key}'. Known models: {known}\n"
            f"(You can also pass --model-path to point at your own .gguf file.)"
        )

    entry = MODEL_REGISTRY[model_key]
    local_path = MODELS_DIR / entry["filename"]

    if local_path.exists():
        return local_path

    print(f"[offline-chat] Model '{model_key}' not found locally.")
    print(f"[offline-chat] Downloading once from Hugging Face: "
          f"{entry['repo_id']}/{entry['filename']}")
    print(f"[offline-chat] Saving to: {local_path}")
    print("[offline-chat] This requires an internet connection ONLY for "
          "this one-time download. After this, the model runs fully offline.")

    try:
        from huggingface_hub import hf_hub_download
    except ImportError:
        raise SystemExit(
            "huggingface_hub is required for the first-time model download.\n"
            "Install it with: pip install huggingface_hub"
        )

    downloaded_path = hf_hub_download(
        repo_id=entry["repo_id"],
        filename=entry["filename"],
        local_dir=str(MODELS_DIR),
    )
    print("[offline-chat] Download complete.")
    return Path(downloaded_path)


def list_models() -> None:
    print("Available models:\n")
    for key, entry in MODEL_REGISTRY.items():
        local_path = MODELS_DIR / entry["filename"]
        status = "downloaded" if local_path.exists() else "not downloaded"
        print(f"  {key:15s}  [{status}]")
        print(f"      {entry['description']}")
    print(f"\nModel files are cached in: {MODELS_DIR}")
