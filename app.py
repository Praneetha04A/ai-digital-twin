"""
AI-Driven Digital Twin Platform

Main Streamlit Application

Features:
- Real-time monitoring
- Digital twin simulation
- Predictive analytics
- Anomaly detection
- Machine health monitoring
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go

from simulator import SystemSimulator
from digital_twin import DigitalTwin


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="AI Digital Twin Platform",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI-Driven Digital Twin Platform")

st.subheader(
    "Real-Time System Monitoring and Predictive Analytics"
)

st.caption(
    "Intelligent simulation | Machine Learning | "
    "Predictive Maintenance"
)


# =====================================
# SESSION INITIALIZATION
# =====================================

if "simulator" not in st.session_state:

    st.session_state.simulator = SystemSimulator()

if "digital_twin" not in st.session_state:

    st.session_state.digital_twin = DigitalTwin()

if "history" not in st.session_state:

    st.session_state.history = []


simulator = st.session_state.simulator

digital_twin = st.session_state.digital_twin


# =====================================
# SIDEBAR
# =====================================

st.sidebar.header("System Configuration")

simulation_speed = st.sidebar.slider(
    "Simulation Interval",
    min_value=1,
    max_value=10,
    value=1
)

st.sidebar.write(
    f"Simulation setting: {simulation_speed}"
)

if st.sidebar.button("Reset Simulation"):

    simulator.reset()

    st.session_state.history = []

    st.rerun()


# =====================================
# GENERATE SYSTEM DATA
# =====================================

st.header("1. Real-Time System Monitoring")

if st.button("Generate New System Reading"):

    reading = simulator.generate_reading()

    analysis = digital_twin.analyze(reading)

    reading.update(analysis)

    st.session_state.history.append(reading)

    st.session_state.history = (
        st.session_state.history[-200:]
    )


if st.session_state.history:

    latest = st.session_state.history[-1]

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "Temperature",
            f"{latest['temperature']:.2f} °C"
        )

    with col2:

        st.metric(
            "Pressure",
            f"{latest['pressure']:.2f} bar"
        )

    with col3:

        st.metric(
            "Vibration",
            f"{latest['vibration']:.2f} mm/s"
        )

    with col4:

        st.metric(
            "Machine Health",
            f"{latest['health_score']:.1f}%"
        )


    # =================================
    # HEALTH STATUS
    # =================================

    st.header("2. System Health Status")

    if latest["anomaly"]:

        st.error(
            "Abnormal operating conditions detected!"
        )

    else:

        st.success(
            "System operating within normal conditions."
        )


    st.write(
        "Predicted Condition:",
        latest["predicted_condition"]
    )


    # =================================
    # SENSOR VISUALIZATION
    # =================================

    st.header("3. Sensor Analytics")

    history_df = pd.DataFrame(
        st.session_state.history
    )

    chart_columns = [
        "temperature",
        "pressure",
        "vibration"
    ]

    for column in chart_columns:

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=history_df["timestamp"],
                y=history_df[column],
                mode="lines+markers",
                name=column
            )
        )

        fig.update_layout(
            title=f"{column.title()} Monitoring",
            xaxis_title="Time",
            yaxis_title=column.title(),
            height=350
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


    # =================================
    # PREDICTIVE ANALYTICS
    # =================================

    st.header("4. Predictive Maintenance")

    prediction = digital_twin.predict_failure(
        latest
    )

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Failure Risk",
            f"{prediction['failure_risk']:.2f}%"
        )

    with col2:

        st.metric(
            "Estimated Remaining Life",
            f"{prediction['remaining_life_hours']:.1f} hours"
        )


    st.write(
        "**Maintenance Recommendation:**"
    )

    st.info(
        prediction["recommendation"]
    )


    # =================================
    # HISTORICAL DATA
    # =================================

    st.header("5. Historical System Data")

    st.dataframe(
        history_df,
        use_container_width=True
    )


else:

    st.info(
        "Click 'Generate New System Reading' "
        "to start the digital twin simulation."
    )


# =====================================
# FOOTER
# =====================================

st.divider()

st.caption(
    "AI Digital Twin Platform | "
    "Machine Learning | Predictive Analytics"
)

def evaluate_reading_status(
    temperature_c: float,
    vibration_mm_s: float,
    load_pct: float,
    timestamp_s: float | None = None,
) -> dict:
    """Validate a single telemetry reading and return status/risk metadata."""
    try:
        from digital_twin import DigitalTwinEngine, TelemetryReading
        import time

        engine = DigitalTwinEngine()
        ts = time.time() if timestamp_s is None else timestamp_s
        reading = TelemetryReading(
            timestamp_s=ts,
            temperature_c=float(temperature_c),
            vibration_mm_s=float(vibration_mm_s),
            load_pct=float(load_pct),
        )
        assessment = engine.ingest(reading, now_s=ts)
        return {
            "ok": True,
            "status": assessment.status,
            "health_score": assessment.health_score,
            "failure_risk": assessment.failure_risk,
            "reasons": assessment.reasons,
        }
    except Exception as exc:
        return {"ok": False, "error": str(exc)}
