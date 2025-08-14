
from fastapi import FastAPI
from pydantic import BaseModel, Field
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from starlette.requests import Request
from starlette.responses import Response
import time, random

app = FastAPI(title="Financial Analytics API", version="1.0.0")

REQUEST_COUNT = Counter("http_requests_total", "Total HTTP requests", ["method", "endpoint", "status"])
LATENCY = Histogram("request_latency_ms", "Request latency (ms)", buckets=(10,25,50,100,200,300,500,1000))

class PredictIn(BaseModel):
    symbol: str = Field(..., description="Ticker symbol, e.g., AAPL")
    window: int = Field(5, ge=1, le=50, description="Lookback window")

def record_metrics(method, endpoint, status, start_ms):
    REQUEST_COUNT.labels(method=method, endpoint=endpoint, status=str(status)).inc()
    LATENCY.observe(max(0, (time.time()*1000 - start_ms)))

@app.middleware("http")
async def metrics_middleware(request: Request, call_next):
    start_ms = time.time()*1000
    try:
        response = await call_next(request)
        status = response.status_code
    except Exception:
        status = 500
        record_metrics(request.method, request.url.path, status, start_ms)
        raise
    record_metrics(request.method, request.url.path, status, start_ms)
    return response

@app.get("/healthz")
def healthz():
    return {"status": "ok"}

@app.post("/predict")
def predict(payload: PredictIn):
    base = random.uniform(-1, 1)
    score = round(sum(random.uniform(-0.5, 0.5) for _ in range(payload.window)) / payload.window + base, 4)
    return {"symbol": payload.symbol.upper(), "window": payload.window, "score": score}

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
