# src/extract.py
import json
import logging
import random
import time
from pathlib import Path
from typing import Iterator, Dict, Any
import requests

BASE_DIR = Path(__file__).resolve().parent.parent
LOG_PATH = BASE_DIR / "logs" / "pipeline.log"
BRONZE_DIR = BASE_DIR / "data" / "bronze"

LOG_PATH.parent.mkdir(parents=True, exist_ok=True)

logger = logging.getLogger("week4_pipeline")
logger.setLevel(logging.INFO)
if not logger.handlers:
    fmt = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
    fh = logging.FileHandler(LOG_PATH, encoding="utf-8")
    fh.setFormatter(fmt)
    sh = logging.StreamHandler()
    sh.setFormatter(fmt)
    logger.addHandler(fh)
    logger.addHandler(sh)


def fetch_page_with_retry(
    url: str,
    params: Dict[str, Any],
    max_retries: int = 6,
    base_delay: float = 0.5,
    timeout: float = 5.0,
) -> Dict[str, Any]:
    attempt = 0
    while True:
        logger.info("REQUEST date=%s page=%s per_page=%s attempt=%d",
                    params["date"], params["page"], params["per_page"], attempt)
        try:
            resp = requests.get(url, params=params, timeout=timeout)
        except requests.RequestException as exc:
            attempt += 1
            if attempt > max_retries:
                raise RuntimeError(f"Max retries exceeded on network error: {exc}") from exc
            wait = base_delay * (2 ** (attempt - 1)) + random.uniform(0, 0.5)
            logger.warning("RETRY reason=exception err=%s attempt=%d wait=%.2fs", exc, attempt, wait)
            time.sleep(wait)
            continue

        status = resp.status_code
        if status == 200:
            return resp.json()

        if status in (429, 503):
            attempt += 1
            if attempt > max_retries:
                raise RuntimeError(f"Max retries exceeded with status {status}")
            retry_after = resp.headers.get("Retry-After")
            if status == 429 and retry_after is not None:
                try:
                    wait = float(retry_after) + random.uniform(0.05, 0.4)
                except ValueError:
                    wait = base_delay * (2 ** (attempt - 1)) + random.uniform(0, 0.5)
                logger.warning("STATUS=429 Retry-After=%s attempt=%d wait=%.2fs", retry_after, attempt, wait)
            else:
                wait = base_delay * (2 ** (attempt - 1)) + random.uniform(0, 0.5)
                logger.warning("STATUS=%d attempt=%d wait=%.2fs", status, attempt, wait)
            time.sleep(wait)
            continue

        resp.raise_for_status()


def iter_pages(
    date_str: str,
    per_page: int = 20,
    api_url: str = "http://localhost:8000/v1/readings",
) -> Iterator[tuple[int, Dict[str, Any]]]:
    page = 1
    while True:
        payload = fetch_page_with_retry(
            api_url,
            {"date": date_str, "page": page, "per_page": per_page},
        )
        items = payload.get("items", [])
        if not items:
            break
        yield page, payload
        if len(items) < per_page:
            break
        page += 1


def extract_day(date_str: str, per_page: int = 20) -> Path:
    out_dir = BRONZE_DIR / date_str
    out_dir.mkdir(parents=True, exist_ok=True)
    total_items = 0
    for page, payload in iter_pages(date_str, per_page=per_page):
        out_file = out_dir / f"page_{page}.json"
        out_file.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        total_items += len(payload.get("items", []))
    logger.info("EXTRACT_DONE date=%s total_items=%d", date_str, total_items)
    return out_dir
