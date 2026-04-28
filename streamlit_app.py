import streamlit as st
import requests

# ---------------- CONFIG ----------------
API_URL = "http://127.0.0.1:8000/predict"  # change if needed

st.set_page_config(
    page_title="Car Price Prediction",
    page_icon="🚗",
    layout="centered"
)

# ---------------- TITLE ----------------
st.title("🚗 Car Price Prediction")
st.caption("This UI sends data to your FastAPI backend and shows predicted selling price.")

# ---------------- INPUTS ----------------
st.subheader("Car Details")

car_name = st.text_input(
    "Car_Name (e.g. swift, ritz, sx4)",
    value="swift"
)

year = st.number_input(
    "Year",
    min_value=1990,
    max_value=2026,
    value=2014,
    step=1
)

present_price = st.number_input(
    "Present Price (in lakhs)",
    min_value=0.0,
    value=5.59
)

kms_driven = st.number_input(
    "Kms Driven",
    min_value=0,
    value=40000
)

fuel_type = st.selectbox(
    "Fuel Type",
    ["Petrol", "Diesel", "CNG"]
)

seller_type = st.selectbox(
    "Seller Type",
    ["Dealer", "Individual"]
)

transmission = st.selectbox(
    "Transmission",
    ["Manual", "Automatic"]
)

owner = st.selectbox(
    "Owner",
    ["0 (First Owner)", "1 (Second Owner)", "2 (Third Owner)", "3+"]
)

# ---------------- PAYLOAD ----------------
payload = {
    "Car_Name": car_name,
    "Year": year,
    "Present_Price": present_price,
    "Kms_Driven": kms_driven,
    "Fuel_Type": fuel_type,
    "Seller_Type": seller_type,
    "Transmission": transmission,
    "Owner": owner
}

st.write("### Payload being sent:")
st.json(payload)

# ---------------- PREDICTION ----------------
if st.button("Predict Price"):
    try:
        response = requests.post(API_URL, json=payload)

        if response.status_code == 200:
            result = response.json()

            st.success(f"Predicted Selling Price: {result['prediction']}")
        else:
            st.error(f"Error: {response.text}")

    except Exception as e:
        st.error(f"Could not connect to API: {e}")