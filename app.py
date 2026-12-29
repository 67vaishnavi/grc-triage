#GRC triage
 
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="GRC Triage",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ GRC Triage")
st.subheader("Third-Party Vendor Risk Assessment")
st.write(
    "Assess third-party vendors and identify potential "
    "security, data privacy and compliance risks."
)

st.divider()

st.header("1. Vendor Information")

vendor_name = st.text_input("Vendor Name")
service = st.text_input("Service Provided")

st.header("2. Risk Assessment Questionnaire")

data_access = st.selectbox(
    "Does the vendor have access to company data?",
    ["No", "Yes"]
)

sensitive_data = st.selectbox(
    "Does the vendor handle sensitive information?",
    ["No", "Yes"]
)

mfa = st.selectbox(
    "Does the vendor use Multi-Factor Authentication (MFA)?",
    ["Yes", "No", "Unknown"]
)

security_policy = st.selectbox(
    "Does the vendor have documented security policies?",
    ["Yes", "No", "Unknown"]
)

certification = st.selectbox(
    "Does the vendor have security certifications?",
    ["Yes", "No", "Unknown"]
)

incident_plan = st.selectbox(
    "Does the vendor have an incident response plan?",
    ["Yes", "No", "Unknown"]
)

st.divider()

if st.button("Assess Vendor Risk", type="primary"):

    if not vendor_name.strip() or not service.strip():
        st.error("Please enter the vendor name and service.")

    else:
        score = 0

        if data_access == "Yes":
            score += 2

        if sensitive_data == "Yes":
            score += 3

        if mfa == "No":
            score += 2
        elif mfa == "Unknown":
            score += 1

        if security_policy == "No":
            score += 2
        elif security_policy == "Unknown":
            score += 1

        if certification == "No":
            score += 1
        elif certification == "Unknown":
            score += 1

        if incident_plan == "No":
            score += 2
        elif incident_plan == "Unknown":
            score += 1

        if score <= 3:
            risk = "Low"
        elif score <= 7:
            risk = "Medium"
        else:
            risk = "High"

        st.header("3. Risk Assessment Results")

        st.write("Vendor:", vendor_name)
        st.write("Service:", service)
        st.metric("Risk Score", f"{score}/12")

        if risk == "Low":
            st.success("LOW RISK - Basic vendor review recommended.")

        elif risk == "Medium":
            st.warning(
                "MEDIUM RISK - Additional vendor review recommended."
            )

        else:
            st.error(
                "HIGH RISK - Detailed security and compliance review required."
            )

        results = pd.DataFrame({
            "Assessment Area": [
                "Company Data Access",
                "Sensitive Information",
                "MFA",
                "Security Policies",
                "Security Certifications",
                "Incident Response Plan"
            ],
            "Response": [
                data_access,
                sensitive_data,
                mfa,
                security_policy,
                certification,
                incident_plan
            ]
        })

        st.subheader("Assessment Details")
        st.dataframe(results, use_container_width=True)

        st.info(
            "This is an initial screening tool. "
            "The result is a preliminary recommendation, "
            "not a final vendor approval."
        )

st.divider()
st.caption("GRC Triage | Third-Party Risk Management")
