import json
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


MODEL_NAME = "Swasthik_assit"
OLLAMA_CHAT_URL = "http://127.0.0.1:11434/api/chat"


class OllamaRequestError(RuntimeError):
    pass


def ask(question: str, timeout: int = 120) -> str:
    request = Request(
        OLLAMA_CHAT_URL,
        data=json.dumps(
            {
                "model": MODEL_NAME,
                "messages": [{"role": "user", "content": question}],
                "stream": False,
            }
        ).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urlopen(request, timeout=timeout) as response:
            result = json.load(response)
    except HTTPError as error:
        detail = error.read().decode("utf-8", errors="replace")
        raise OllamaRequestError(
            f"Ollama returned HTTP {error.code}: {detail}"
        ) from error
    except URLError as error:
        raise OllamaRequestError(
            f"Could not connect to Ollama at {OLLAMA_CHAT_URL}: {error.reason}"
        ) from error
    except TimeoutError as error:
        raise OllamaRequestError("The request to Ollama timed out.") from error
    except json.JSONDecodeError as error:
        raise OllamaRequestError("Ollama returned invalid JSON.") from error

    try:
        return result["message"]["content"].strip()
    except (KeyError, TypeError) as error:
        raise OllamaRequestError(
            "Ollama's response did not contain a message."
        ) from error


def main() -> int:
    print(f"{MODEL_NAME} - ask questions about the resume (type 'quit' to exit).")
    while True:
        try:
            question = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return 0

        if question.lower() in {"quit", "exit"}:
            return 0
        if not question:
            continue

        try:
            print(f"{MODEL_NAME}: {ask(question)}")
        except OllamaRequestError as error:
            print(f"Error: {error}", file=sys.stderr)
            return 1


if __name__ == "__main__":
    raise SystemExit(main())
