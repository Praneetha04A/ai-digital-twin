"""
Digital Twin Intelligence Engine

Project:
AI-Driven Digital Twin Platform

Responsibilities:
1. Monitor virtual system conditions.
2. Analyze sensor parameters.
3. Detect abnormal operating conditions.
4. Calculate machine health score.
5. Estimate failure risk.
6. Recommend predictive maintenance.
"""

import numpy as np


class DigitalTwin:

    def __init__(self):

        self.normal_temperature = 65.0
        self.normal_pressure = 5.0
        self.normal_vibration = 2.0

        self.temperature_limit = 90.0
        self.pressure_limit = 8.0
        self.vibration_limit = 7.0

        self.readings = []


    # =====================================
    # SYSTEM CONDITION ANALYSIS
    # =====================================

    def analyze(self, reading):

        temperature = reading["temperature"]
        pressure = reading["pressure"]
        vibration = reading["vibration"]

        self.readings.append(reading)

        # Detect abnormal conditions

        anomaly = (
            temperature > self.temperature_limit
            or temperature < 20
            or pressure > self.pressure_limit
            or pressure < 1
            or vibration > self.vibration_limit
            or vibration < 0
        )

        # Calculate individual health scores

        temperature_health = max(
            0,
            100 - abs(
                temperature - self.normal_temperature
            ) * 2
        )

        pressure_health = max(
            0,
            100 - abs(
                pressure - self.normal_pressure
            ) * 12
        )

        vibration_health = max(
            0,
            100 - vibration * 10
        )

        # Overall machine health

        health_score = (
            temperature_health * 0.30
            + pressure_health * 0.30
            + vibration_health * 0.40
        )

        # Operating condition

        if health_score >= 85:

            condition = "Healthy"

        elif health_score >= 65:

            condition = "Warning"

        else:

            condition = "Critical"

        return {

            "anomaly": anomaly,

            "health_score": round(
                health_score,
                2
            ),

            "predicted_condition": condition,

            "temperature_health": round(
                temperature_health,
                2
            ),

            "pressure_health": round(
                pressure_health,
                2
            ),

            "vibration_health": round(
                vibration_health,
                2
            )
        }


    # =====================================
    # FAILURE RISK ESTIMATION
    # =====================================

    def predict_failure(self, reading):

        temperature = reading["temperature"]
        pressure = reading["pressure"]
        vibration = reading["vibration"]

        # Risk components

        temperature_risk = np.clip(
            (temperature - 65) / 35 * 100,
            0,
            100
        )

        pressure_risk = np.clip(
            abs(pressure - 5) / 5 * 100,
            0,
            100
        )

        vibration_risk = np.clip(
            vibration / 10 * 100,
            0,
            100
        )

        # Weighted risk calculation

        failure_risk = (
            temperature_risk * 0.30
            + pressure_risk * 0.25
            + vibration_risk * 0.45
        )

        failure_risk = float(
            np.clip(failure_risk, 0, 100)
        )

        # Estimate remaining useful life

        remaining_life = max(
            0,
            1000 * (1 - failure_risk / 100)
        )

        # Maintenance recommendation

        if failure_risk >= 70:

            recommendation = (
                "Immediate inspection and maintenance "
                "are recommended."
            )

        elif failure_risk >= 40:

            recommendation = (
                "Schedule preventive maintenance "
                "and inspect system parameters."
            )

        else:

            recommendation = (
                "System is operating within acceptable "
                "simulated conditions. Continue monitoring."
            )

        return {

            "failure_risk": round(
                failure_risk,
                2
            ),

            "remaining_life_hours": round(
                remaining_life,
                2
            ),

            "recommendation": recommendation
        }


    # =====================================
    # SYSTEM SUMMARY
    # =====================================

    def get_system_summary(self):

        if not self.readings:

            return {
                "total_readings": 0,
                "average_temperature": None,
                "average_pressure": None,
                "average_vibration": None
            }

        return {

            "total_readings": len(
                self.readings
            ),

            "average_temperature": round(
                np.mean([
                    r["temperature"]
                    for r in self.readings
                ]),
                2
            ),

            "average_pressure": round(
                np.mean([
                    r["pressure"]
                    for r in self.readings
                ]),
                2
            ),

            "average_vibration": round(
                np.mean([
                    r["vibration"]
                    for r in self.readings
                ]),
                2
            )
        }


if __name__ == "__main__":

    twin = DigitalTwin()

    sample_reading = {

        "temperature": 85.0,
        "pressure": 6.5,
        "vibration": 5.5
    }

    analysis = twin.analyze(
        sample_reading
    )

    prediction = twin.predict_failure(
        sample_reading
    )

    print("System Analysis:")
    print(analysis)

    print("\nFailure Prediction:")
    print(prediction)

    print("\nSystem Summary:")
    print(twin.get_system_summary())

    from dataclasses import dataclass
from typing import Dict, Iterable, List, Optional

TEMP_WARN_C: float = 85.0
TEMP_CRIT_C: float = 100.0
VIBRATION_WARN_MM_S: float = 4.5
VIBRATION_CRIT_MM_S: float = 7.1
MAX_STALE_SECONDS: float = 30.0


@dataclass(frozen=True)
class TelemetryReading:
    timestamp_s: float
    temperature_c: float
    vibration_mm_s: float
    load_pct: float


@dataclass(frozen=True)
class TwinAssessment:
    status: str
    health_score: float
    failure_risk: float
    reasons: List[str]


class DigitalTwinEngine:
    """Validates telemetry, updates rolling state, and computes health/risk."""

    def __init__(self, window_size: int = 20) -> None:
        if window_size <= 0:
            raise ValueError("window_size must be positive")
        self.window_size = window_size
        self.history: List[TelemetryReading] = []

    def validate(self, reading: TelemetryReading, now_s: Optional[float] = None) -> None:
        values = (reading.temperature_c, reading.vibration_mm_s, reading.load_pct)
        if any(v != v or abs(v) == float("inf") for v in values):
            raise ValueError("Telemetry contains NaN or Inf")
        if now_s is not None and (now_s - reading.timestamp_s) > MAX_STALE_SECONDS:
            raise ValueError("Stale telemetry reading")

    def ingest(self, reading: TelemetryReading, now_s: Optional[float] = None) -> TwinAssessment:
        self.validate(reading, now_s=now_s)
        self.history.append(reading)
        if len(self.history) > self.window_size:
            self.history.pop(0)

        reasons: List[str] = []
        penalty = 0.0

        if reading.temperature_c >= TEMP_CRIT_C:
            reasons.append("Critical temperature")
            penalty += 50.0
        elif reading.temperature_c >= TEMP_WARN_C:
            reasons.append("Elevated temperature")
            penalty += 20.0

        if reading.vibration_mm_s >= VIBRATION_CRIT_MM_S:
            reasons.append("Critical vibration")
            penalty += 45.0
        elif reading.vibration_mm_s >= VIBRATION_WARN_MM_S:
            reasons.append("Elevated vibration")
            penalty += 18.0

        health = max(0.0, min(100.0, 100.0 - penalty))
        risk = round(1.0 - (health / 100.0), 3)
        status = "CRITICAL" if risk >= 0.5 else ("WARN" if risk >= 0.2 else "HEALTHY")

        return TwinAssessment(status=status, health_score=health, failure_risk=risk, reasons=reasons)

    def batch_summary(self, readings: Iterable[TelemetryReading]) -> Dict[str, float]:
        items = list(readings)
        if not items:
            return {"count": 0.0, "avg_temp_c": 0.0, "avg_vibration_mm_s": 0.0}
        return {
            "count": float(len(items)),
            "avg_temp_c": sum(r.temperature_c for r in items) / len(items),
            "avg_vibration_mm_s": sum(r.vibration_mm_s for r in items) / len(items),
        }
