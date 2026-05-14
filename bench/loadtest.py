"""Простой нагрузочный тест для /api/messages.

Шлёт N конкурентных запросов с одним и тем же текстовым вопросом,
замеряет p50/p95/p99 latency и эффективный RPS.

Использование (после `uv run python run.py`):

    uv run python -m bench.loadtest \\
        --url http://localhost:18001/api/messages \\
        --concurrency 4 \\
        --requests 20 \\
        --question "Покажи 5 пользователей"

Цель — не догнать продовый load-test, а зафиксировать порядок latency
и поймать регрессии (если p95 удваивается — заметим).
"""

from __future__ import annotations

import argparse
import asyncio
import statistics
import time
from dataclasses import dataclass

import httpx


@dataclass
class RequestResult:
    elapsed_s: float
    status: int
    error: str | None = None


async def _one_request(
    client: httpx.AsyncClient,
    url: str,
    question: str,
    timeout_s: float,
) -> RequestResult:
    start = time.perf_counter()
    try:
        resp = await client.post(
            url,
            json={"messages": [{"role": "user", "content": question}]},
            timeout=timeout_s,
        )
        elapsed = time.perf_counter() - start
        return RequestResult(elapsed_s=elapsed, status=resp.status_code)
    except (httpx.TimeoutException, httpx.RequestError) as exc:
        elapsed = time.perf_counter() - start
        return RequestResult(
            elapsed_s=elapsed,
            status=-1,
            error=f"{type(exc).__name__}: {exc}",
        )


async def _bounded(sem: asyncio.Semaphore, coro):
    async with sem:
        return await coro


async def run_load_test(
    url: str,
    concurrency: int,
    total_requests: int,
    question: str,
    timeout_s: float,
) -> list[RequestResult]:
    sem = asyncio.Semaphore(concurrency)
    async with httpx.AsyncClient() as client:
        tasks = [
            _bounded(sem, _one_request(client, url, question, timeout_s))
            for _ in range(total_requests)
        ]
        return await asyncio.gather(*tasks)


def _percentile(values: list[float], p: float) -> float:
    if not values:
        return 0.0
    s = sorted(values)
    k = (len(s) - 1) * (p / 100)
    f = int(k)
    c = min(f + 1, len(s) - 1)
    if f == c:
        return s[f]
    return s[f] + (s[c] - s[f]) * (k - f)


def _summarise(results: list[RequestResult], wall_s: float) -> dict:
    successes = [r for r in results if 200 <= r.status < 300]
    failures = [r for r in results if not (200 <= r.status < 300)]
    elapsed = [r.elapsed_s for r in successes]

    return {
        "total": len(results),
        "ok": len(successes),
        "fail": len(failures),
        "wall_s": wall_s,
        "effective_rps": len(successes) / wall_s if wall_s > 0 else 0,
        "p50_s": _percentile(elapsed, 50) if elapsed else None,
        "p95_s": _percentile(elapsed, 95) if elapsed else None,
        "p99_s": _percentile(elapsed, 99) if elapsed else None,
        "min_s": min(elapsed) if elapsed else None,
        "max_s": max(elapsed) if elapsed else None,
        "mean_s": statistics.mean(elapsed) if elapsed else None,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--url",
        default="http://localhost:18001/api/messages",
        help="URL of the /api/messages endpoint",
    )
    parser.add_argument(
        "--concurrency",
        type=int,
        default=4,
        help="Number of concurrent in-flight requests",
    )
    parser.add_argument(
        "--requests",
        type=int,
        default=20,
        help="Total number of requests to send",
    )
    parser.add_argument(
        "--question",
        default="How many users are there?",
        help="Question text to send",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=60.0,
        help="Per-request timeout in seconds",
    )
    args = parser.parse_args()

    print(
        f"Sending {args.requests} requests at concurrency={args.concurrency} "
        f"to {args.url}"
    )
    start = time.perf_counter()
    results = asyncio.run(
        run_load_test(
            args.url,
            args.concurrency,
            args.requests,
            args.question,
            args.timeout,
        )
    )
    wall = time.perf_counter() - start
    summary = _summarise(results, wall)

    print("\n=== Load test summary ===")
    for k, v in summary.items():
        if isinstance(v, float) and v is not None:
            print(f"  {k}: {v:.3f}")
        else:
            print(f"  {k}: {v}")

    if summary["fail"] > 0:
        print("\n=== Failures ===")
        for r in results:
            if not (200 <= r.status < 300):
                print(f"  status={r.status} error={r.error}")
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
