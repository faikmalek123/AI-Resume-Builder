
import streamlit as st

st.set_page_config(
    page_title="AI Resume Builder",
    page_icon="📄",
    layout="centered"
)

st.title("📄 AI Resume Builder")
st.subheader("Create Your Professional Resume")

st.write("Enter your details below to create your resume.")

name = st.text_input("Full Name")
email = st.text_input("Email Address")
phone = st.text_input("Phone Number")
education = st.text_area("Education")
skills = st.text_area("Skills")
experience = st.text_area("Work Experience")

if st.button("Generate Resume"):

    if name and email:
        st.success("Resume Generated Successfully!")

        st.markdown("---")
        st.header(name)
        st.write("Email:", email)
        st.write("Phone:", phone)

        st.subheader("Education")
        st.write(education)

        st.subheader("Skills")
        st.write(skills)

        st.subheader("Experience")
        st.write(experience)

    else:
        st.warning("Please enter your name and email.")
