"""
Command-line interface for offline-chat-cli.

Usage:
    offline-chat                      # start chatting with the default model
    offline-chat --model qwen2.5-0.5b # use a specific (small/fast) model
    offline-chat --list-models        # show available models
    offline-chat --model-path FILE    # use your own local .gguf file

In-chat commands:
    /reset      clear the conversation
    /save NAME  save the conversation to disk
    /exit       quit (also Ctrl+D / Ctrl+C)
"""

import argparse
import sys
from pathlib import Path

from .config import DEFAULT_MODEL_KEY, DEFAULT_SYSTEM_PROMPT
from .downloader import resolve_model_path, list_models
from .chatbot import OfflineChatbot
from .history import save_history


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="offline-chat",
        description="A free, fully offline, local personal chatbot for your terminal.",
    )
    parser.add_argument(
        "--model", default=DEFAULT_MODEL_KEY,
        help=f"Model to use from the built-in registry (default: {DEFAULT_MODEL_KEY}).",
    )
    parser.add_argument(
        "--model-path", default=None,
        help="Path to your own local .gguf model file (skips download/registry).",
    )
    parser.add_argument(
        "--list-models", action="store_true",
        help="List available models and exit.",
    )
    parser.add_argument(
        "--system", default=DEFAULT_SYSTEM_PROMPT,
        help="System prompt to set the assistant's behavior.",
    )
    parser.add_argument(
        "--temperature", type=float, default=0.7,
        help="Sampling temperature (default: 0.7).",
    )
    parser.add_argument(
        "--max-tokens", type=int, default=512,
        help="Max tokens generated per reply (default: 512).",
    )
    parser.add_argument(
        "--ctx", type=int, default=4096,
        help="Context window size in tokens (default: 4096).",
    )
    return parser


def repl(bot: OfflineChatbot) -> None:
    print("Offline chatbot ready. Type /exit to quit, /reset to clear history, "
          "/save [name] to save the chat.\n")
    while True:
        try:
            user_input = input("you> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nbye!")
            break

        if not user_input:
            continue

        if user_input in ("/exit", "/quit"):
            print("bye!")
            break

        if user_input == "/reset":
            bot.reset()
            print("[conversation cleared]\n")
            continue

        if user_input.startswith("/save"):
            parts = user_input.split(maxsplit=1)
            name = parts[1] if len(parts) > 1 else None
            path = save_history(bot.history, name)
            print(f"[saved to {path}]\n")
            continue

        print("bot> ", end="", flush=True)
        try:
            for token in bot.ask_stream(user_input):
                print(token, end="", flush=True)
        except KeyboardInterrupt:
            print("\n[generation interrupted]")
            continue
        print("\n")


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.list_models:
        list_models()
        sys.exit(0)

    if args.model_path:
        model_path = Path(args.model_path)
        if not model_path.exists():
            raise SystemExit(f"Model file not found: {model_path}")
    else:
        model_path = resolve_model_path(args.model)

    print(f"[offline-chat] Loading model from {model_path} ...")
    bot = OfflineChatbot(
        model_path=model_path,
        system_prompt=args.system,
        n_ctx=args.ctx,
        temperature=args.temperature,
        max_tokens=args.max_tokens,
    )
    print("[offline-chat] Model loaded. Running 100% locally, no internet needed.\n")

    repl(bot)


if __name__ == "__main__":
    main()
