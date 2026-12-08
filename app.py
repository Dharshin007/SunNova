import streamlit as st
import numpy as np
import pickle
from pathlib import Path

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="SunNova | Solar Prediction",
    page_icon="☀️",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #fffde7, #e8f5e9);
}

/* Main title */
.main-title {
    text-align: center;
    color: #14532d !important;
    font-size: 50px;
    font-weight: 900;
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #1f2937 !important;
    font-size: 18px;
    font-weight: 600;
}

/* ALL TEXT DARK */
.stApp p,
.stApp label,
.stApp span,
.stApp div,
.stApp li {
    color: #172b20;
}

/* Input labels */
.stNumberInput label,
.stSelectbox label,
.stTextInput label {
    color: #14532d !important;
    font-size: 17px !important;
    font-weight: 800 !important;
}

/* Input boxes */
.stNumberInput input {
    color: #111827 !important;
    background-color: #ffffff !important;
    font-size: 17px !important;
    font-weight: 700 !important;
    border: 2px solid #86b98c !important;
    border-radius: 10px !important;
}

/* Input focus */
.stNumberInput input:focus {
    border: 2px solid #15803d !important;
}

/* Section headings */
.section-title {
    color: #14532d !important;
    font-size: 24px;
    font-weight: 900;
}

/* Prediction button */
div.stButton > button {
    background: linear-gradient(90deg, #facc15, #f59e0b);
    color: #14532d !important;
    border: 2px solid #d97706;
    border-radius: 12px;
    padding: 12px;
    font-size: 19px;
    font-weight: 900;
    width: 100%;
}

div.stButton > button p {
    color: #14532d !important;
    font-weight: 900 !important;
}

div.stButton > button:hover {
    background: #eab308;
    border: 2px solid #14532d;
}

/* Result metric cards */
div[data-testid="stMetric"] {
    background-color: #ffffff !important;
    border: 2px solid #86b98c;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 3px 10px #c8e6c9;
}

/* Metric labels */
div[data-testid="stMetricLabel"],
div[data-testid="stMetricLabel"] p {
    color: #14532d !important;
    font-size: 17px !important;
    font-weight: 800 !important;
}

/* Metric values */
div[data-testid="stMetricValue"],
div[data-testid="stMetricValue"] div {
    color: #111827 !important;
    font-size: 27px !important;
    font-weight: 900 !important;
}

/* Footer */
.footer {
    text-align: center;
    color: #14532d !important;
    padding: 20px;
    font-size: 15px;
    font-weight: 700;
}

/* Success and error messages */
.stAlert p {
    color: #14532d !important;
    font-weight: 700 !important;
}

/* Divider */
hr {
    border-color: #86b98c !important;
}

</style>
""", unsafe_allow_html=True)


# ---------------- LOAD MODEL ----------------

@st.cache_resource
def load_model():

    model_path = Path(__file__).parent / "Solar_prediction.pkl"

    with open(model_path, "rb") as file:
        model = pickle.load(file)

    return model


try:
    model = load_model()
    model_loaded = True

except FileNotFoundError:
    model_loaded = False
    st.error("Solar_prediction.pkl not found! Check your project folder.")

except Exception as e:
    model_loaded = False
    st.error(f"Unable to load model: {e}")


# ---------------- HEADER ----------------

st.markdown(
    '<div class="main-title">☀️ SunNova</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Smart Solar Energy Production & Efficiency Prediction System</div>',
    unsafe_allow_html=True
)

st.write("")


# ---------------- INTRODUCTION ----------------

st.markdown("""
<div style="
background:linear-gradient(90deg,#fef3c7,#dcfce7);
padding:22px;
border-radius:15px;
text-align:center;
border:2px solid #86b98c;">

<h2 style="color:#14532d !important;">
🌞 Harness the Power of the Sun!
</h2>

<p style="color:#1f2937 !important;font-size:16px;font-weight:600;">
Predict solar energy generation, power output and estimated energy loss
using Machine Learning.
</p>

</div>
""", unsafe_allow_html=True)

st.write("")


# ---------------- INPUT SECTION ----------------

st.markdown(
    '<p class="section-title">🌱 Enter Solar Panel & Environmental Details</p>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:

    temperature = st.number_input(
        "🌡️ Temperature (°C)",
        min_value=-50.0,
        max_value=100.0,
        value=30.0,
        step=0.5
    )

    solar_irradiance = st.number_input(
        "☀️ Solar Irradiance (W/m²)",
        min_value=0.0,
        value=800.0,
        step=10.0
    )


with col2:

    humidity = st.number_input(
        "💧 Humidity (%)",
        min_value=0.0,
        max_value=100.0,
        value=50.0,
        step=1.0
    )

    wind_speed = st.number_input(
        "💨 Wind Speed (m/s)",
        min_value=0.0,
        value=5.0,
        step=0.5
    )


with col3:

    panel_area = st.number_input(
        "🔋 Panel Area (m²)",
        min_value=0.01,
        value=10.0,
        step=1.0
    )

    panel_efficiency = st.number_input(
        "⚡ Panel Efficiency (%)",
        min_value=0.0,
        max_value=100.0,
        value=20.0,
        step=1.0
    )


st.write("")
st.divider()


# ---------------- PREDICTION SECTION ----------------

st.markdown(
    '<p class="section-title">🚀 Generate Solar Prediction</p>',
    unsafe_allow_html=True
)

if st.button("☀️ Predict Solar Energy"):

    if model_loaded:

        try:

            input_data = np.array([[
                temperature,
                solar_irradiance,
                humidity,
                wind_speed,
                panel_area,
                panel_efficiency
            ]])

            prediction = np.asarray(
                model.predict(input_data)
            ).reshape(1, -1)

            if prediction.shape[1] != 3:

                st.error(
                    "The model must return exactly 3 outputs: "
                    "Energy Generated, Power Output and Energy Loss."
                )

            else:

                energy_generated = float(prediction[0][0])
                power_output = float(prediction[0][1])
                energy_loss = float(prediction[0][2])

                st.success("Prediction generated successfully! 🌞")

                st.markdown(
                    '<p class="section-title">📊 Solar Prediction Results</p>',
                    unsafe_allow_html=True
                )

                result1, result2, result3 = st.columns(3)

                with result1:
                    st.metric(
                        "⚡ Energy Generated",
                        f"{energy_generated:,.2f}"
                    )

                with result2:
                    st.metric(
                        "🔆 Power Output",
                        f"{power_output:,.2f}"
                    )

                with result3:
                    st.metric(
                        "📉 Energy Loss",
                        f"{energy_loss:,.2f}"
                    )

                st.write("")

                st.markdown("""
                <div style="
                background:#dcfce7;
                padding:20px;
                border-radius:15px;
                border:2px solid #86b98c;
                text-align:center;">

                <h3 style="color:#14532d !important;">
                ☀️ SunNova Prediction Completed!
                </h3>

                <p style="color:#1f2937 !important;font-weight:600;">
                Your solar energy production estimates are ready.
                </p>

                </div>
                """, unsafe_allow_html=True)

        except Exception as e:

            st.error(f"Prediction error: {e}")


# ---------------- FOOTER ----------------

st.write("")
st.divider()

st.markdown("""
<div class="footer">

☀️ SunNova | Smart Solar Energy Prediction System

<br><br>

Powered by Machine Learning & Streamlit

<br><br>

🌱 Building a Brighter and Sustainable Future

</div>
""", unsafe_allow_html=True)