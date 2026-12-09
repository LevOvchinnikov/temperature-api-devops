"""API конвертации температуры; инструментализация подключается в create_app."""

import os
from typing import Annotated

from fastapi import FastAPI, Query
from pydantic import BaseModel

from app.metrics import instrument_app


class Conversion(BaseModel):
    celsius: float
    fahrenheit: float


def create_app() -> FastAPI:
    application = FastAPI(
        title=os.getenv("APP_NAME", "Temperature API"),
        version=os.getenv("APP_VERSION", "0.1.0"),
    )

    @application.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    @application.get("/convert", response_model=Conversion)
    def convert(
        celsius: Annotated[
            float,
            Query(ge=-273.15, le=1_000_000, allow_inf_nan=False),
        ],
    ) -> Conversion:
        return Conversion(celsius=celsius, fahrenheit=celsius * 9 / 5 + 32)

    instrument_app(application)
    return application


app = create_app()
