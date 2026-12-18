import asyncio
import logging
import time
import uuid

from fastapi import FastAPI, HTTPException, Request

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


app = FastAPI()


@app.middleware("http")
async def log_requests(request: Request, call_next):
    request_id = uuid.uuid4().hex[:8]
    request.state.request_id = request_id
    start = time.perf_counter()
    response = await call_next(request)
    end = time.perf_counter()
    logger.info(
        "[%s] %s %s -> %s (%.3f s)",
        request_id,
        request.method,
        request.url.path,
        response.status_code,
        end - start,
    )
    response.headers["X-Request-ID"] = request_id
    return response


QUOTES = {
    1: "Talk is cheap. Show me the code.",
    2: "First, solve the problem. Then, write the code.",
    3: "Simple is better than complex.",
}


@app.get("/quotes/{quote_id}")
async def check_quote(quote_id: int):
    await asyncio.sleep(1)
    if quote_id not in QUOTES:
        raise HTTPException(status_code=404, detail="Quote not found.")
    return {"id": quote_id, "text": QUOTES[quote_id]}
