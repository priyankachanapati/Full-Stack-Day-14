"""Activity 2B (A131): stream the answer to the terminal with the synchronous Groq client.

Each text piece is printed as soon as it arrives (`flush=True`), so the answer appears
gradually. The script reports time to first token and total time, and token usage from the
final chunk. The loop blocks this thread until the stream ends.

    uv run --env-file ../.env python -m activities.a2_stream_sync
"""

import argparse
import sys
import time

import groq

from activities.common import DEFAULT_TIMEOUT, MODEL, SYSTEM_PROMPT, api_key, print_usage

PROMPT = "Explain in about 120 words how a help desk should handle a suspected phishing email."


def stream(client: groq.Groq, prompt: str = PROMPT, out=sys.stdout) -> dict:
    started = time.perf_counter()
    first = None
    pieces = 0
    usage = None
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT.split(" Answer")[0]},
            {"role": "user", "content": prompt},
        ],
        stream=True,
        max_completion_tokens=600,
    )
    try:
        for chunk in response:
            text = chunk.choices[0].delta.content if chunk.choices else None
            if text:
                first = first or time.perf_counter()
                pieces += 1
                print(text, end="", flush=True, file=out)
            if chunk.x_groq and chunk.x_groq.usage:
                usage = chunk.x_groq.usage
    finally:
        response.close()
    end = time.perf_counter()
    return {
        "pieces": pieces,
        "time_to_first_token_ms": round((first - started) * 1000) if first else None,
        "total_ms": round((end - started) * 1000),
        "prompt_tokens": usage.prompt_tokens if usage else None,
        "completion_tokens": usage.completion_tokens if usage else None,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--timeout", type=float, default=DEFAULT_TIMEOUT)
    args = parser.parse_args()
    client = groq.Groq(api_key=api_key(), timeout=args.timeout, max_retries=0)
    print(f"Synchronous streaming, model {MODEL}\n")
    try:
        stats = stream(client)
    except groq.RateLimitError:
        sys.exit("\nRate limited (429). Try again in a minute.")
    except groq.APITimeoutError:
        sys.exit(f"\nTimed out after {args.timeout:g} s.")
    except groq.APIError as exc:
        sys.exit(f"\nProvider error: {type(exc).__name__}")
    print_usage("stream", **stats)


if __name__ == "__main__":
    main()
