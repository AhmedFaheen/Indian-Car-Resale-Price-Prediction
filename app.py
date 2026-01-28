import streamlit as st
import time

from src.prediction import predict_car_price
from src.llm_advisor import get_ai_explanation


st.set_page_config(
    page_title="Indian Car Resale Price Prediction with AI Advisor",
    layout="wide",
    initial_sidebar_state="expanded"
)


def inject_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    body {
        background: linear-gradient(-45deg, #0f2027, #203a43, #2c5364, #141e30);
        background-size: 400% 400%;
        animation: gradientBG 18s ease infinite;
    }

    @keyframes gradientBG {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    .glass {
        background: rgba(255, 255, 255, 0.12);
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border-radius: 22px;
        padding: 32px;
        box-shadow: 0 10px 36px rgba(0,0,0,0.45);
        transition: all 0.35s ease;
        margin-bottom: 24px;
    }

    .glass:hover {
        transform: translateY(-6px);
        box-shadow: 0 20px 44px rgba(0,0,0,0.55);
    }

    .hero-title {
        font-size: 3.1rem;
        font-weight: 700;
        color: #ffffff;
        margin-bottom: 8px;
    }

    .hero-subtitle {
        font-size: 1.25rem;
        color: #dcdcdc;
    }

    .section-title {
        font-size: 1.6rem;
        font-weight: 600;
        color: #ffffff;
        margin-bottom: 10px;
    }

    .bullet {
        color: #e0e0e0;
        font-size: 1.05rem;
        margin-bottom: 6px;
    }

    .price {
        font-size: 2.9rem;
        font-weight: 700;
        color: #00ffd5;
        margin-top: 10px;
    }

    .ai-badge {
        display: inline-block;
        padding: 6px 14px;
        border-radius: 999px;
        background: linear-gradient(135deg, #00ffd5, #00bfa5);
        color: #00332d;
        font-weight: 600;
        font-size: 0.8rem;
        margin-bottom: 12px;
    }

    .footer {
        text-align: center;
        color: #cfcfcf;
        font-size: 0.85rem;
        margin-top: 50px;
        padding-bottom: 20px;
    }
    </style>
    """, unsafe_allow_html=True)


def sidebar():
    st.sidebar.title("Navigation")
    return st.sidebar.radio("Go to", ["Home", "Predict Price"])


def hero_section():
    st.markdown("""
    <div class="glass">
        <div class="hero-title">Indian Car Resale Price Prediction</div>
        <div class="hero-subtitle">
            Real-world ML system with an AI advisor that explains every prediction
        </div>
    </div>
    """, unsafe_allow_html=True)


def home_content():
    st.markdown("""
    <div class="glass">
        <div class="section-title">How This Project Works</div>
        <div class="bullet">• Real Indian used-car data is cleaned and prepared offline</div>
        <div class="bullet">• A Linear Regression model is trained to predict resale price</div>
        <div class="bullet">• The trained model is saved and used for live predictions</div>
        <div class="bullet">• An AI advisor explains the prediction in simple language</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="glass">
        <div class="section-title">What Makes This Project Unique</div>
        <div class="bullet">• Uses real CarDekho-style Indian market data</div>
        <div class="bullet">• Explainable ML instead of black-box deep learning</div>
        <div class="bullet">• AI explanations powered by local LLM (Ollama)</div>
        <div class="bullet">• Fully offline capable and modular architecture</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="glass">
        <div class="section-title">Who This Is For</div>
        <div class="bullet">• Car buyers checking fair resale value</div>
        <div class="bullet">• Data science interview demonstrations</div>
        <div class="bullet">• End-to-end ML + LLM project showcase</div>
    </div>
    """, unsafe_allow_html=True)


def input_section():
    st.markdown("<div class='glass'>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)

    with col1:
        vehicle_age = st.number_input("Vehicle Age (Years)", 0, 25, 5)
        km_driven = st.number_input("Kilometers Driven", 0, 500000, 60000)

    with col2:
        fuel_type = st.selectbox("Fuel Type", ["Petrol", "Diesel", "CNG", "Electric"])
        transmission_type = st.selectbox("Transmission", ["Manual", "Automatic"])

    with col3:
        seller_type = st.selectbox("Seller Type", ["Individual", "Dealer", "Trustmark Dealer"])
        seats = st.selectbox("Seats", [4, 5, 6, 7])

    enable_ai = st.checkbox("Enable AI Advisor Explanation", value=True)

    predict = st.button("Predict Resale Price")
    st.markdown("</div>", unsafe_allow_html=True)

    return predict, enable_ai, vehicle_age, km_driven, fuel_type, transmission_type, seller_type, seats


def loading(text):
    with st.spinner(text):
        time.sleep(1.2)


def price_section(price):
    st.markdown("<div class='glass'>", unsafe_allow_html=True)
    st.markdown("### Predicted Resale Price")
    st.markdown(f"<div class='price'>₹ {int(price):,}</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)


def ai_explanation_section(explanation):
    st.markdown("<div class='glass'>", unsafe_allow_html=True)
    st.markdown("<span class='ai-badge'>AI Advisor</span>", unsafe_allow_html=True)
    st.markdown("### Why this price?")
    st.write(explanation)
    st.markdown("</div>", unsafe_allow_html=True)


def footer():
    st.markdown("""
    <div class="footer">
        © 2026 Indian Car Resale Price Prediction with AI Advisor
    </div>
    """, unsafe_allow_html=True)


def main():
    inject_css()
    page = sidebar()

    if page == "Home":
        hero_section()
        home_content()

    if page == "Predict Price":
        hero_section()
        (
            predict,
            enable_ai,
            vehicle_age,
            km_driven,
            fuel_type,
            transmission_type,
            seller_type,
            seats
        ) = input_section()

        if predict:
            loading("Running ML model...")
            predicted_price = predict_car_price(
                vehicle_age=vehicle_age,
                km_driven=km_driven,
                fuel_type=fuel_type,
                transmission_type=transmission_type,
                seller_type=seller_type,
                seats=seats
            )

            price_section(predicted_price)

            if enable_ai:
                loading("AI Advisor is analyzing the prediction...")
                explanation = get_ai_explanation(
                    vehicle_age=vehicle_age,
                    km_driven=km_driven,
                    fuel_type=fuel_type,
                    transmission_type=transmission_type,
                    seller_type=seller_type,
                    seats=seats,
                    predicted_price=predicted_price
                )
                ai_explanation_section(explanation)

    footer()


if __name__ == "__main__":
    main()
