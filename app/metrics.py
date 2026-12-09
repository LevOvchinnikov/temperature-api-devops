"""Инструментализация FastAPI для экспорта метрик Prometheus на /metrics."""

import time
from collections.abc import Awaitable, Callable

from fastapi import FastAPI, Request, Response
from prometheus_client import (
    CONTENT_TYPE_LATEST,
    CollectorRegistry,
    Counter,
    Gauge,
    Histogram,
    generate_latest,
)

LATENCY_BUCKETS = (
    0.001,
    0.0025,
    0.005,
    0.01,
    0.025,
    0.05,
    0.1,
    0.25,
    0.5,
    1.0,
    2.5,
    5.0,
)


def instrument_app(application: FastAPI) -> None:
    """Подключает HTTP-метрики и эндпоинт GET /metrics к экземпляру FastAPI."""
    registry = CollectorRegistry()

    requests_total = Counter(
        "http_requests_total",
        "Общее количество обработанных HTTP-запросов.",
        ["method", "handler", "status"],
        registry=registry,
    )
    request_duration = Histogram(
        "http_request_duration_seconds",
        "Длительность обработки HTTP-запросов в секундах.",
        ["method", "handler"],
        buckets=LATENCY_BUCKETS,
        registry=registry,
    )
    requests_in_progress = Gauge(
        "http_requests_in_progress",
        "Количество HTTP-запросов, находящихся в обработке.",
        ["method"],
        registry=registry,
    )

    @application.middleware("http")
    async def collect_http_metrics(
        request: Request,
        call_next: Callable[[Request], Awaitable[Response]],
    ) -> Response:
        if request.url.path == "/metrics":
            return await call_next(request)

        method = request.method
        in_progress = requests_in_progress.labels(method=method)
        in_progress.inc()
        started_at = time.perf_counter()
        status_code = 500
        try:
            response = await call_next(request)
            status_code = response.status_code
            return response
        finally:
            elapsed = time.perf_counter() - started_at
            in_progress.dec()
            route = request.scope.get("route")
            handler = getattr(route, "path", None) or "unmatched"
            requests_total.labels(
                method=method,
                handler=handler,
                status=str(status_code),
            ).inc()
            request_duration.labels(
                method=method,
                handler=handler,
            ).observe(elapsed)

    @application.get("/metrics", response_class=Response)
    def metrics() -> Response:
        return Response(
            content=generate_latest(registry),
            media_type=CONTENT_TYPE_LATEST,
        )
