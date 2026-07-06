import streamlit as st

st.title("🚜 AI Farmer Copilot")

region = st.text_input("Enter Region")

if st.button("Analyze"):

    if region == "Andhra Pradesh":

        st.success("Crop: Rice")
        st.info("Weather: Sunny")
        st.warning("Fertilizer: Urea")
        st.write("Price: ₹2200/quintal")