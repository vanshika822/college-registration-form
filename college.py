import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import datetime
import os
import gspread
from google.oauth2.service_account import Credentials
import json


st.set_page_config("College Student Registeration Form")
col1, col2 = st.columns([1, 5])

with col1:
    image_path = os.path.join(os.path.dirname(__file__), "logo.png")
    st.image(image_path, width=90)
    

with col2:
    st.title("Guru Gobind Singh College for Women")
    st.subheader("Student Registeration Form")

st.markdown("---")



scope = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

creds = Credentials.from_service_account_info(
      json.loads(st.secrets["gcp_service_account"]),
    scopes=scope
)



client = gspread.authorize(creds)

sheet = client.open("student registeration data spreadsheet").sheet1




with st.form("Student_form"):

    name = st.text_input("Enter Your Name: ")
    roll_no = st.number_input("Enter Your Roll Number: ",min_value=0,max_value=1000)
    registration_no = st.number_input("Enter Your Registration Number: ",min_value=0,step=1)
    father_name= st.text_input("Enter Your Father's Name: ")
    mother_name= st.text_input("Ener Your Mother's Name: ")
    date_of_birth= st.date_input("Select Your Date Of Birth: ",min_value=datetime.date(1999,1,1))
    gender= st.selectbox("Select Your Gender: ",['Male','Female','Other'])
    email=st.text_input("Enter Your Email: ")
    mobile_no = st.text_input("Enter Your Mobile Number: ")
    course = st.radio("Select Your Course: ",[ "BCA","B.Sc","B.Com","BA","BBA","MCA","M.Sc","MA"])
    sem=st.selectbox("Select Your Semester: ",['1','2','3','4','5','6'])
    address=st.text_area("Enter Your Address: ",'Type here...')
    submit=st.form_submit_button("Submit")
if submit:

    if (
        name == "" or
        father_name == "" or
        mother_name == "" or
        email == "" or
        mobile_no == "" or
        address == "" or
        registration_no == 0 or
        roll_no == 0 
     ):
        st.error("⚠ Please fill all required fields.")
    elif len(mobile_no)!=10 or not mobile_no.isdigit():
        st.error("Please enter a valid 10 digit number")
    elif "@" not in email or "." not in email:
        st.error("⚠ Enter a valid email address.")
    else:
        try:
            sheet.append_row([name,roll_no,registration_no,father_name,mother_name,str(date_of_birth),gender,email,mobile_no,course,sem,address])
            st.success(" Registration Submitted Successfully!")
        except Exception as e:
            st.error(f"Error: {e}")
    

        st.subheader("Student Details")

        st.write("Name:", name)
        st.write("Roll No:", roll_no)
        st.write("Registration No:", registration_no)
        st.write("Father's Name:", father_name)
        st.write("Mother's Name:", mother_name)
        st.write("Date of Birth:", date_of_birth)
        st.write("Gender:", gender)
        st.write("Email:", email)
        st.write("Mobile Number:", mobile_no)
        st.write("Course:", course)
        st.write("Semester:", sem)
        st.write("Address:", address)

st.markdown("---")

if st.button("🔄 Reset / Clear Form"):
    st.session_state.clear()
    st.rerun()
st.markdown(
    """
    <center>
    <h5>Guru Gobind Singh College for Women</h5>
    Sector-26, Chandigarh
    </center>
    """,
    unsafe_allow_html=True
)