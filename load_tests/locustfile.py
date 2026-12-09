"""Сценарий нагрузочного тестирования Temperature API с помощью Locust."""

import random

from locust import HttpUser, between, task

VALID_TEMPERATURES = (-273.15, -40.0, 0.0, 20.0, 25.0, 36.6, 100.0, 500.0)
INVALID_TEMPERATURES = ("invalid", "-300", "1000001")


class TemperatureApiUser(HttpUser):
    """Моделирует запросы пользователей к эндпоинтам конвертации и проверки здоровья."""

    wait_time = between(0.05, 0.2)

    @task(7)
    def convert_valid_temperature(self) -> None:
        celsius = random.choice(VALID_TEMPERATURES)
        expected_fahrenheit = celsius * 9 / 5 + 32
        with self.client.get(
            "/convert",
            params={"celsius": celsius},
            name="/convert [200 valid]",
            catch_response=True,
        ) as response:
            if response.status_code != 200:
                response.failure(f"Неожиданный код ответа: {response.status_code}")
                return
            payload = response.json()
            if abs(payload.get("fahrenheit", 0.0) - expected_fahrenheit) > 1e-4:
                response.failure("Некорректный расчёт температуры в ответе")

    @task(2)
    def check_health(self) -> None:
        self.client.get("/health", name="/health")

    @task(1)
    def convert_invalid_temperature(self) -> None:
        bad_value = random.choice(INVALID_TEMPERATURES)
        with self.client.get(
            "/convert",
            params={"celsius": bad_value},
            name="/convert [422 validation]",
            catch_response=True,
        ) as response:
            if response.status_code == 422:
                response.success()
            else:
                code = response.status_code
                response.failure(f"Ожидался HTTP 422, получен {code}")
