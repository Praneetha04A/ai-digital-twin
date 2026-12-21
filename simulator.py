"""
Physical System Simulator

Project:
AI-Driven Digital Twin Platform

Responsibilities:

1. Simulate physical machine behaviour.
2. Generate sensor readings.
3. Simulate temperature variations.
4. Simulate pressure variations.
5. Simulate vibration changes.
6. Introduce abnormal operating conditions.
7. Generate timestamped system data.
"""

import random
from datetime import datetime

import numpy as np


class SystemSimulator:

    def __init__(self, seed=None):

        if seed is not None:
            random.seed(seed)
            np.random.seed(seed)

        self.time_step = 0

        self.temperature = 65.0
        self.pressure = 5.0
        self.vibration = 2.0
        self.speed = 1500.0

        self.degradation = 0.0

        self.history = []


    # =====================================
    # GENERATE SENSOR READING
    # =====================================

    def generate_reading(self):

        self.time_step += 1

        # Simulate gradual equipment degradation

        self.degradation += random.uniform(
            0.0,
            0.15
        )

        # Temperature simulation

        temperature_noise = np.random.normal(
            0,
            2
        )

        self.temperature = (
            65
            + self.degradation * 0.4
            + temperature_noise
        )

        # Pressure simulation

        pressure_noise = np.random.normal(
            0,
            0.2
        )

        self.pressure = (
            5
            - self.degradation * 0.005
            + pressure_noise
        )

        # Vibration simulation

        vibration_noise = np.random.normal(
            0,
            0.3
        )

        self.vibration = (
            2
            + self.degradation * 0.04
            + vibration_noise
        )

        # Machine speed simulation

        speed_noise = np.random.normal(
            0,
            10
        )

        self.speed = (
            1500
            - self.degradation * 0.2
            + speed_noise
        )

        # Introduce occasional abnormal conditions

        if random.random() < 0.05:

            self.temperature += random.uniform(
                10,
                20
            )

            self.vibration += random.uniform(
                2,
                5
            )

        # Ensure physically meaningful values

        self.temperature = max(
            0,
            float(self.temperature)
        )

        self.pressure = max(
            0,
            float(self.pressure)
        )

        self.vibration = max(
            0,
            float(self.vibration)
        )

        self.speed = max(
            0,
            float(self.speed)
        )

        reading = {

            "timestamp": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),

            "time_step": self.time_step,

            "temperature": round(
                self.temperature,
                2
            ),

            "pressure": round(
                self.pressure,
                2
            ),

            "vibration": round(
                self.vibration,
                2
            ),

            "speed": round(
                self.speed,
                2
            ),

            "degradation": round(
                self.degradation,
                2
            )
        }

        self.history.append(reading)

        return reading


    # =====================================
    # GENERATE MULTIPLE READINGS
    # =====================================

    def generate_batch(self, count=100):

        if count <= 0:
            raise ValueError(
                "Count must be greater than zero."
            )

        return [
            self.generate_reading()
            for _ in range(count)
        ]


    # =====================================
    # RESET SIMULATION
    # =====================================

    def reset(self):

        self.time_step = 0

        self.temperature = 65.0
        self.pressure = 5.0
        self.vibration = 2.0
        self.speed = 1500.0

        self.degradation = 0.0

        self.history = []


    # =====================================
    # GET SIMULATION HISTORY
    # =====================================

    def get_history(self):

        return self.history


if __name__ == "__main__":

    simulator = SystemSimulator(seed=42)

    print("Digital Twin Simulation Started")

    for reading in simulator.generate_batch(10):

        print(reading)

import random
from typing import Iterator

try:
    from digital_twin import TelemetryReading
except ImportError:
    TelemetryReading = None  # type: ignore[assignment,misc]


def stream_telemetry(
    steps: int = 10,
    seed: int = 42,
    dt_s: float = 1.0,
) -> Iterator[dict]:
    """Yield deterministic simulated telemetry dicts for stream ingestion."""
    rng = random.Random(seed)
    temp_c = 68.0
    vib_mm_s = 2.1
    load_pct = 55.0

    for step in range(steps):
        temp_c = max(20.0, temp_c + rng.uniform(-1.5, 2.8))
        vib_mm_s = max(0.2, vib_mm_s + rng.uniform(-0.35, 0.55))
        load_pct = max(0.0, min(100.0, load_pct + rng.uniform(-4.0, 5.0)))
        yield {
            "timestamp_s": float(step) * dt_s,
            "temperature_c": round(temp_c, 2),
            "vibration_mm_s": round(vib_mm_s, 2),
            "load_pct": round(load_pct, 2),
        }
