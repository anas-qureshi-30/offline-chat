"""
Core offline chatbot logic, built on llama-cpp-python (local llama.cpp
inference — no server, no API key, no internet needed once the model
file is on disk).
"""

from pathlib import Path
from typing import Iterator, List, Dict

from .config import DEFAULT_SYSTEM_PROMPT


class OfflineChatbot:
    def __init__(
        self,
        model_path: Path,
        system_prompt: str = DEFAULT_SYSTEM_PROMPT,
        n_ctx: int = 4096,
        n_threads: int | None = None,
        temperature: float = 0.7,
        max_tokens: int = 512,
    ):
        try:
            from llama_cpp import Llama
        except ImportError:
            raise SystemExit(
                "llama-cpp-python is not installed.\n"
                "Install it with: pip install llama-cpp-python"
            )

        self.temperature = temperature
        self.max_tokens = max_tokens

        self.llm = Llama(
            model_path=str(model_path),
            n_ctx=n_ctx,
            n_threads=n_threads,  # None = let llama.cpp auto-detect
            verbose=False,
        )

        self.history: List[Dict[str, str]] = [
            {"role": "system", "content": system_prompt}
        ]

    def reset(self, system_prompt: str = DEFAULT_SYSTEM_PROMPT) -> None:
        self.history = [{"role": "system", "content": system_prompt}]

    def ask_stream(self, user_message: str) -> Iterator[str]:
        """Send a message and yield the reply token-by-token (streaming)."""
        self.history.append({"role": "user", "content": user_message})

        stream = self.llm.create_chat_completion(
            messages=self.history,
            temperature=self.temperature,
            max_tokens=self.max_tokens,
            stream=True,
        )

        reply_parts: List[str] = []
        for chunk in stream:
            delta = chunk["choices"][0]["delta"]
            token = delta.get("content")
            if token:
                reply_parts.append(token)
                yield token

        full_reply = "".join(reply_parts)
        self.history.append({"role": "assistant", "content": full_reply})

    def ask(self, user_message: str) -> str:
        """Non-streaming convenience wrapper."""
        return "".join(self.ask_stream(user_message))
