import streamlit as st
import pickle
import numpy as np
import os

# Page Configuration
st.set_page_config(
    page_title="House Price Prediction System",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS Styling for Enhanced UI
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        color: #1E3A8A;
        font-weight: 700;
        margin-bottom: 0.2rem;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #4B5563;
        margin-bottom: 2rem;
    }
    .card {
        background-color: #F9FAFB;
        padding: 20px;
        border-radius: 10px;
        border: 1px solid #E5E7EB;
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# Load the trained machine learning model safely
@st.cache_resource
def load_model():
    model_path = 'model.pkl'
    if os.path.exists(model_path):
        with open(model_path, 'rb') as f:
            return pickle.load(f)
    return None

model = load_model()

# Sidebar Setup
with st.sidebar:
    st.image("https://img.icons8.com/color/96/real-estate.png", width=80)
    st.title("Navigation & Info")
    st.info(
        "This application uses a trained **Random Forest Regressor** model "
        "to estimate housing prices based on local demographics and property attributes."
    )
    st.markdown("---")
    st.markdown("### 🛠️ Tech Stack")
    st.markdown("- **Framework:** Streamlit")
    st.markdown("- **ML Library:** Scikit-Learn")
    st.markdown("- **Language:** Python")
    st.markdown("---")
    st.markdown("**Academic Year:** 2026")

# Main Page Layout
st.markdown('<p class="main-header">🏠 Real Estate House Price Prediction</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Seamlessly forecast property market values using machine intelligence.</p>', unsafe_allow_html=True)

# Check if model exists
if model is None:
    st.error("⚠️ **Model File Missing:** `model.pkl` could not be found in the directory. Please make sure you upload or place your trained model file alongside `app.py`.")
else:
    # Use columns to structure layout nicely
    left_col, right_col = st.columns([2, 1], gap="large")

    with left_col:
        st.markdown("### Enter Block & Property Details")
        
        with st.form("prediction_form"):
            # Group inputs into structured sections using columns
            c1, c2 = st.columns(2)
            
            with c1:
                median_income = st.number_input(
                    "Median Income ($10k units)", 
                    min_value=0.0, max_value=20.0, value=3.5, step=0.1, 
                    help="Median household income within the block."
                )
                housing_median_age = st.number_input(
                    "Housing Median Age (Years)", 
                    min_value=1, max_value=100, value=25, step=1, 
                    help="Average age of houses in the neighborhood block."
                )
            
            with c2:
                total_rooms = st.number_input(
                    "Total Rooms", 
                    min_value=1, max_value=20000, value=2000, step=10, 
                    help="Total number of rooms across homes in the block."
                )
                total_bedrooms = st.number_input(
                    "Total Bedrooms", 
                    min_value=1, max_value=5000, value=400, step=5, 
                    help="Total number of bedrooms across homes in the block."
                )
            
            st.markdown("<br>", unsafe_allow_html=True)
            submit_button = st.form_submit_button(label="🔮 Calculate Estimated Price", use_container_width=True)

    with right_col:
        st.markdown("### 📊 Quick Guide")
        st.markdown("""
        <div class="card">
        <b>How to use:</b><br>
        1. Fill in the regional block attributes on the left.<br>
        2. Click <b>Calculate Estimated Price</b>.<br>
        3. Review the model's predicted market value instantly!
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### 💡 Model Status")
        st.success("Model `model.pkl` loaded successfully and ready for inference.")

    # Prediction Logic & Output Display
    if submit_button:
        try:
            # Format inputs into a 2D array
            input_features = np.array([[median_income, housing_median_age, total_rooms, total_bedrooms]])
            
            # Predict house price
            prediction = model.predict(input_features)
            
            # Display results in a gorgeous container block
            st.markdown("---")
            st.subheader("🎯 Evaluation & Prediction Result")
            
            res_col1, res_col2 = st.columns([1, 2])
            with res_col1:
                st.metric(label="Estimated Market Value", value=f"${prediction[0]:,.2f}")
            with res_col2:
                st.info("The prediction is computed in real-time based on the weighted feature patterns learned during model training.")
            
            st.balloons()
            
        except Exception as e:
            st.error(f"An error occurred during prediction inference: {e}")