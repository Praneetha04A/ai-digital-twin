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
