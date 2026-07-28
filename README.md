# offline-chat-cli

A completely **free**, **offline**, personal chatbot you run in your terminal.

- Runs 100% locally on your CPU (or GPU, if configured) via [llama.cpp](https://github.com/ggerganov/llama.cpp) / `llama-cpp-python`.
- No API keys, no subscriptions, no accounts.
- The **only** network access is a one-time download of open-source model
  weights (from Hugging Face) the first time you use a model. After that,
  you can turn off Wi-Fi entirely and keep chatting.
- Installable with `pip`, runs as a normal CLI command: `offline-chat`.

## 1. Requirements

- Python 3.9+
- ~1–4 GB free disk space (depending on model chosen)
- A C compiler (gcc/clang or MSVC) — needed the first time `pip` builds
  `llama-cpp-python`. On most systems `pip` handles this automatically
  via prebuilt wheels; if it doesn't, see "Troubleshooting" below.

## 2. Install

Clone or copy this project folder, then from inside it run:

```bash
pip install .
```

(Or, for an editable/dev install: `pip install -e .`)

This installs the package and adds an `offline-chat` command to your PATH.

> You can also publish this to PyPI yourself (`python -m build` then
> `twine upload dist/*`) so others can simply run `pip install offline-chat-cli`.

## 3. First run

```bash
offline-chat
```

The first time you run it with a given model, it downloads the model
weights (a few hundred MB to ~2GB, one time only) to `~/.offline_chat/models/`.
Every run after that is fully offline.

To see available models before downloading:

```bash
offline-chat --list-models
```

To pick a specific one:

```bash
offline-chat --model qwen2.5-0.5b   # smallest / fastest
offline-chat --model qwen2.5-1.5b   # default, good balance
offline-chat --model qwen2.5-3b     # better quality, needs more RAM/CPU
```

To use a `.gguf` file you already downloaded yourself:

```bash
offline-chat --model-path /path/to/your-model.gguf
```

## 4. Chatting

```
you> what's a good way to learn Rust?
bot> ...streamed local response...
```

In-chat commands:
- `/reset` — clear the conversation and start fresh
- `/save mychat` — save the current conversation to `~/.offline_chat/history/mychat.json`
- `/exit` — quit (Ctrl+D / Ctrl+C also work)

## 5. Customizing behavior

```bash
offline-chat --system "You are a terse Linux sysadmin assistant." \
              --temperature 0.3 \
              --max-tokens 300
```

## 6. Troubleshooting

- **`llama-cpp-python` fails to build**: upgrade pip first
  (`pip install --upgrade pip`), then retry. On Apple Silicon / Linux with
  a GPU you can enable acceleration, e.g.:
  ```bash
  CMAKE_ARGS="-DGGML_METAL=on" pip install llama-cpp-python   # Apple Silicon
  CMAKE_ARGS="-DGGML_CUDA=on" pip install llama-cpp-python    # NVIDIA GPU
  ```
- **Responses are slow**: use a smaller model (`qwen2.5-0.5b`), or reduce
  `--max-tokens` and `--ctx`.
- **Change where models/history are stored**: set the `OFFLINE_CHAT_HOME`
  environment variable before running.

## 7. Uninstall

```bash
pip uninstall offline-chat-cli
rm -rf ~/.offline_chat   # optional: remove cached models/history
```
# offline-chat
# offline-chat-cli
