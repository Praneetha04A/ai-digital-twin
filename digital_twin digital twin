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
