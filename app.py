import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Telco Churn Predictor", page_icon="📉")
model = joblib.load("churn_model.joblib")

THRESHOLD = 0.5

st.title("Telco Customer Churn Predictor")
st.write("Provide customer details to evaluate their risk of churn")

yn = ["Yes", "No"]

c1, c2 = st.columns(2)
with c1:
    gender = st.selectbox("Gender", ["Female", "Male"])
    senior = st.selectbox("Senior citizen", ["No", "Yes"])
    partner = st.selectbox("Partner", yn)
    dependents = st.selectbox("Dependents", yn)
    tenure = st.slider("Tenure (months)", 0, 72, 12)
    phone = st.selectbox("Phone service", yn)

    # बदलाव 1: phone नहीं है तो Multiple lines में सिर्फ़ "No phone service"
    lines_opts = ["No", "Yes"] if phone == "Yes" else ["No phone service"]
    lines = st.selectbox("Multiple lines", lines_opts)

    internet = st.selectbox("Internet service", ["Fiber optic", "DSL", "No"])
    contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
    paperless = st.selectbox("Paperless billing", yn)

# बदलाव 2: internet नहीं है तो सारी add-on services में सिर्फ़ "No internet service"
svc = ["Yes", "No"] if internet != "No" else ["No internet service"]

with c2:
    security = st.selectbox("Online security", svc)
    backup = st.selectbox("Online backup", svc)
    device = st.selectbox("Device protection", svc)
    tech = st.selectbox("Tech support", svc)
    tv = st.selectbox("Streaming TV", svc)
    movies = st.selectbox("Streaming movies", svc)
    payment = st.selectbox("Payment method", ["Electronic check", "Mailed check",
                           "Bank transfer (automatic)", "Credit card (automatic)"])
    monthly = st.number_input("Monthly charges", min_value=18.0, max_value=118.75,
                              value=70.0, step=1.0)
    # बदलाव 3: caption में वही range जो असल में लगी है
    st.caption("The model has seen monthly charges between 18 and 118.75.")

total = tenure * monthly   # estimate: tenure x monthly charges

if st.button("Predict churn risk"):
    if tenure <= 12:   tg = "0-1yr"
    elif tenure <= 24: tg = "1-2yr"
    elif tenure <= 48: tg = "2-4yr"
    else:              tg = "4+yr"

    num_services = sum(s == "Yes" for s in [security, backup, device, tech, tv, movies])
    auto_pay = "Yes" if "automatic" in payment else "No"

    row = pd.DataFrame([{
        "gender": gender, "SeniorCitizen": senior, "Partner": partner,
        "Dependents": dependents, "tenure": tenure, "PhoneService": phone,
        "MultipleLines": lines, "InternetService": internet,
        "OnlineSecurity": security, "OnlineBackup": backup,
        "DeviceProtection": device, "TechSupport": tech,
        "StreamingTV": tv, "StreamingMovies": movies, "Contract": contract,
        "PaperlessBilling": paperless, "PaymentMethod": payment,
        "MonthlyCharges": monthly, "TotalCharges": total,
        "tenure_group": tg, "num_services": num_services, "auto_pay": auto_pay,
    }])

    prob = model.predict_proba(row)[0, 1]
    level = "High" if prob > 0.7 else "Medium" if prob > 0.4 else "Low"

    st.metric("Churn probability", f"{prob:.1%}")
    st.write(f"Risk level: **{level}**")
    if prob >= THRESHOLD:
        st.error("This customer is at risk of churn. Consider offering a retention incentive to encourage them to stay.")
    else:
        st.success("This customer has a low risk of churn.")