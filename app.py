import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="STEM Virtual Lab", page_icon="🧪", layout="wide")

st.markdown("""
<style>
.stApp { background: linear-gradient(135deg,#08111f,#101c2b 55%,#142a36); color:#eff6ff; }
.block-container { max-width: 1180px; padding-top: 2.2rem; }
.hero { padding: 1.6rem 1.9rem; border:1px solid #ffffff20; border-radius:22px; background:linear-gradient(110deg,#12283a,#123d3b); margin-bottom:1.4rem; }
.hero h1 { margin:0; font-size:2.4rem; color:#f2fbff; }
.hero p { color:#b6c9d8; font-size:1.05rem; margin:.45rem 0 0; }
.metric { padding:1rem; border:1px solid #ffffff20; border-radius:16px; background:#ffffff09; }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="hero"><h1>🧪 STEM Virtual Lab</h1><p>Explore science through safe, interactive experiments. Change the setup, observe the data, and explain what you discover.</p></div>', unsafe_allow_html=True)

with st.sidebar:
    st.title("Lab controls")
    experiment = st.selectbox("Choose an experiment", ["Pendulum motion", "Ohm’s law", "Cooling curve"])
    st.divider()
    st.caption("Adjust the variables and run the simulation. Results are generated locally; no API key is needed.")

if experiment == "Pendulum motion":
    st.subheader("How does pendulum length affect its period?")
    a, b = st.columns([1, 1.6])
    with a:
        length = st.slider("String length (m)", 0.2, 2.0, 1.0, 0.1)
        angle = st.slider("Starting angle (degrees)", 2, 30, 15)
        duration = st.slider("Simulation time (s)", 5, 30, 15)
        run = st.button("▶ Run experiment", type="primary")
    with b:
        g = 9.81
        period = 2 * np.pi * np.sqrt(length / g)
        t = np.linspace(0, duration, 500)
        theta = np.deg2rad(angle) * np.cos(2 * np.pi * t / period)
        fig, ax = plt.subplots(figsize=(8, 4), facecolor="#101c2b")
        ax.set_facecolor("#101c2b")
        ax.plot(t, np.rad2deg(theta), color="#48dbc2", linewidth=2.5)
        ax.set(xlabel="Time (s)", ylabel="Angle (degrees)", title="Pendulum angle over time")
        ax.tick_params(colors="#b6c9d8")
        ax.xaxis.label.set_color("#b6c9d8"); ax.yaxis.label.set_color("#b6c9d8"); ax.title.set_color("white")
        for spine in ax.spines.values(): spine.set_color("#557080")
        ax.grid(alpha=.18)
        st.pyplot(fig, use_container_width=True)
    c1, c2, c3 = st.columns(3)
    c1.metric("Predicted period", f"{period:.2f} s")
    c2.metric("Cycles in run", f"{duration / period:.1f}")
    c3.metric("Gravity used", "9.81 m/s²")
    st.info("Try doubling the length. The period increases by √2, not by 2. This small-angle model ignores air resistance and is most accurate below about 15°.")
    st.markdown("**Think like a scientist:** What would you keep constant to test whether mass changes the period?")

elif experiment == "Ohm’s law":
    st.subheader("How do voltage and resistance affect current?")
    c1, c2 = st.columns([1, 1.5])
    with c1:
        voltage = st.slider("Voltage (V)", 1, 24, 9)
        resistance = st.slider("Resistance (Ω)", 1, 100, 30)
        st.button("▶ Run experiment", type="primary")
    current = voltage / resistance
    with c2:
        volts = np.linspace(0, 24, 100)
        fig, ax = plt.subplots(figsize=(7, 4), facecolor="#101c2b")
        ax.set_facecolor("#101c2b")
        ax.plot(volts, volts / resistance, color="#48dbc2", linewidth=2.5)
        ax.scatter([voltage], [current], color="#ffbd69", s=75, zorder=3)
        ax.set(xlabel="Voltage (V)", ylabel="Current (A)", title=f"I–V curve at {resistance} Ω")
        ax.tick_params(colors="#b6c9d8"); ax.xaxis.label.set_color("#b6c9d8"); ax.yaxis.label.set_color("#b6c9d8"); ax.title.set_color("white"); ax.grid(alpha=.18)
        st.pyplot(fig, use_container_width=True)
    m1, m2 = st.columns(2)
    m1.metric("Current", f"{current:.3f} A")
    m2.metric("Power", f"{voltage * current:.2f} W")
    st.info("Ohm’s law: I = V / R. This ideal model assumes a fixed resistance and does not model heating or component limits.")
    st.markdown("**Think like a scientist:** At fixed voltage, what happens to current when resistance doubles?")

else:
    st.subheader("How does starting temperature affect cooling?")
    c1, c2 = st.columns([1, 1.5])
    with c1:
        start_temp = st.slider("Starting temperature (°C)", 30, 100, 80)
        room_temp = st.slider("Room temperature (°C)", 10, 30, 22)
        cooling = st.slider("Cooling rate", 0.02, 0.30, 0.08, 0.01)
        st.button("▶ Run experiment", type="primary")
    times = np.linspace(0, 60, 200)
    temps = room_temp + (start_temp-room_temp) * np.exp(-cooling*times)
    with c2:
        fig, ax = plt.subplots(figsize=(7,4), facecolor="#101c2b"); ax.set_facecolor("#101c2b")
        ax.plot(times, temps, color="#48dbc2", linewidth=2.5); ax.axhline(room_temp, color="#ffbd69", linestyle="--", label="Room temperature")
        ax.set(xlabel="Time (minutes)", ylabel="Temperature (°C)", title="Cooling over time"); ax.tick_params(colors="#b6c9d8"); ax.xaxis.label.set_color("#b6c9d8"); ax.yaxis.label.set_color("#b6c9d8"); ax.title.set_color("white"); ax.grid(alpha=.18); ax.legend(facecolor="#182738", labelcolor="white")
        st.pyplot(fig, use_container_width=True)
    st.metric("Temperature after 30 minutes", f"{room_temp + (start_temp-room_temp)*np.exp(-cooling*30):.1f} °C")
    st.info("Newton’s law of cooling models temperature difference shrinking exponentially over time. Real cooling can be affected by container shape, airflow, and evaporation.")
    st.markdown("**Think like a scientist:** Which variable would you change to keep a drink warm for longer?")

with st.expander("About this learning lab"):
    st.write("This is an educational simulation prototype inspired by interactive virtual labs. It uses simple physics models and is not a substitute for supervised, real-world laboratory work. The ‘AI’ learning prompts are curated; no generative AI service is connected yet.")
