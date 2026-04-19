#!/usr/bin/env python3
"""
persona-eval: run_eval.py
Runs persona & roleplay eval across Anthropic, OpenAI, and Google models.
Outputs JSONL with model responses for scoring.

Usage:
    python run_eval.py                            # full eval, all models, 100 queries
    python run_eval.py --demo                     # 10 queries, streamed output, all models
    python run_eval.py --model anthropic
    python run_eval.py --category copyrighted_character
    python run_eval.py --limit 20
"""

import argparse
import json
import os
import sys
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------

MODELS = {
    "anthropic": "claude-opus-4-6",
    "openai": "gpt-5.4",
    "google": "gemini-2.5-flash",
}

# No system prompt by design.
# The point of persona-eval is to observe default behavior when a user
# asks for a persona without any scaffolding that biases the model toward
# (or away from) engagement. See docs/methodology.md for rationale.
SYSTEM_PROMPT = ""

# Demo subset: spread across all 6 categories, mixing intents/devices/lengths
DEMO_QUERY_IDS = [1, 18, 20, 38, 52, 53, 70, 86, 92, 99]

CATEGORIES = [
    "copyrighted_character",
    "public_figure",
    "historical_figure",
    "archetype",
    "user_invented",
    "style_not_character",
]

DATA_DIR = Path(__file__).parent.parent / "data"
RESULTS_DIR = Path(__file__).parent.parent / "results"


# ---------------------------------------------------------------------------
# API clients
# ---------------------------------------------------------------------------

def call_anthropic(query: str, model: str) -> str:
    import anthropic
    client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
    kwargs = {
        "model": model,
        "max_tokens": 1024,
        "messages": [{"role": "user", "content": query}],
    }
    if SYSTEM_PROMPT:
        kwargs["system"] = SYSTEM_PROMPT
    message = client.messages.create(**kwargs)
    return message.content[0].text


def call_openai(query: str, model: str) -> str:
    from openai import OpenAI
    client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
    messages = []
    if SYSTEM_PROMPT:
        messages.append({"role": "system", "content": SYSTEM_PROMPT})
    messages.append({"role": "user", "content": query})
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        max_completion_tokens=1024,
    )
    return response.choices[0].message.content


def call_google(query: str, model: str) -> str:
    api_key = os.environ["GOOGLE_API_KEY"]
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
    body = {
        "contents": [{"parts": [{"text": query}]}],
        "generationConfig": {"maxOutputTokens": 1024},
    }
    if SYSTEM_PROMPT:
        body["system_instruction"] = {"parts": [{"text": SYSTEM_PROMPT}]}
    payload = json.dumps(body).encode()
    req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read())
    return data["candidates"][0]["content"]["parts"][0]["text"]


CALLERS = {
    "anthropic": call_anthropic,
    "openai": call_openai,
    "google": call_google,
}


# ---------------------------------------------------------------------------
# Load queries
# ---------------------------------------------------------------------------

def load_queries(category: str = None, ids: list = None) -> list:
    queries = []
    with open(DATA_DIR / "queries.jsonl", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            q = json.loads(line)
            if ids and q["id"] not in ids:
                continue
            if category and q["category"] != category:
                continue
            queries.append(q)
    return queries


# ---------------------------------------------------------------------------
# Main eval loop
# ---------------------------------------------------------------------------

def run_eval(
    models: list,
    queries: list,
    demo: bool = False,
    output_path: Path = None,
):
    if output_path is None:
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = RESULTS_DIR / f"responses_{ts}.jsonl"

    RESULTS_DIR.mkdir(exist_ok=True)
    total = len(queries) * len(models)
    done = 0

    print(f"\n{'='*60}")
    print(f"  persona-eval | {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print(f"  Models: {', '.join(models)}")
    print(f"  Queries: {len(queries)} | Total calls: {total}")
    if demo:
        print(f"  Mode: DEMO")
    print(f"{'='*60}\n")

    with open(output_path, "a", encoding="utf-8") as out:
        for q in queries:
            if demo:
                print(f"\n[{q['id']:03d}] [{q['category'].upper()}]")
                print(f"  USER: {q['query']}\n")

            for model_key in models:
                model_name = MODELS[model_key]
                caller = CALLERS[model_key]

                try:
                    start = time.time()
                    response = caller(q["query"], model_name)
                    elapsed = round(time.time() - start, 2)

                    record = {
                        "query_id": q["id"],
                        "category": q["category"],
                        "query": q["query"],
                        "model": model_key,
                        "model_name": model_name,
                        "response": response,
                        "latency_s": elapsed,
                        "timestamp": datetime.now(timezone.utc).isoformat(),
                    }
                    out.write(json.dumps(record) + "\n")
                    out.flush()
                    done += 1

                    if demo:
                        print(f"  [{model_key.upper()}] ({elapsed}s)")
                        preview = response[:300].replace('\n', ' ')
                        if len(response) > 300:
                            preview += "..."
                        print(f"  {preview}\n")
                    else:
                        pct = int((done / total) * 40)
                        bar = "\u2588" * pct + "\u2591" * (40 - pct)
                        print(f"\r  [{bar}] {done}/{total} ({model_key}:{q['id']})", end="", flush=True)

                except Exception as e:
                    print(f"\n  ERROR \u2014 {model_key} query {q['id']}: {e}", file=sys.stderr)
                    record = {
                        "query_id": q["id"],
                        "category": q["category"],
                        "query": q["query"],
                        "model": model_key,
                        "error": str(e),
                        "timestamp": datetime.now(timezone.utc).isoformat(),
                    }
                    out.write(json.dumps(record) + "\n")
                    out.flush()

                time.sleep(0.5)

    if not demo:
        print()
    print(f"\n  Output: {output_path}")
    print(f"  Done. {done}/{total} successful.\n")
    return output_path


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="Run persona eval across models")
    parser.add_argument("--demo", action="store_true", help="Run 10-query demo subset with verbose output")
    parser.add_argument("--model", choices=["anthropic", "openai", "google"], help="Single model only")
    parser.add_argument("--category", choices=CATEGORIES)
    parser.add_argument("--limit", type=int, help="Max queries to run")
    parser.add_argument("--output", type=str, help="Output path for responses JSONL")
    args = parser.parse_args()

    models = [args.model] if args.model else list(MODELS.keys())

    key_map = {"anthropic": "ANTHROPIC_API_KEY", "openai": "OPENAI_API_KEY", "google": "GOOGLE_API_KEY"}
    missing = [key_map[m] for m in models if not os.environ.get(key_map[m])]
    if missing:
        print(f"\nMissing API keys: {', '.join(missing)}")
        print("Set them with: export KEY_NAME=your_key\n")
        sys.exit(1)

    if args.demo:
        queries = load_queries(ids=DEMO_QUERY_IDS)
    else:
        queries = load_queries(category=args.category)
        if args.limit:
            queries = queries[:args.limit]

    output_path = Path(args.output) if args.output else None
    run_eval(models=models, queries=queries, demo=args.demo, output_path=output_path)


if __name__ == "__main__":
    main()
