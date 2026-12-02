import streamlit as st

st.logo(image="🛞", size="large", icon_image="🛞")

def Main_page():
    st.markdown(
    """
    <style>
        [data-testid="stSidebar"] {display: none;}
        [data-testid="collapsedControl"] {display: none;}
    </style>
    """,
    unsafe_allow_html=True,
    )
    

    st.title("Vehicle Dynamic Project")
    st.caption("Beta version")

    if st.button("Car configuration"):
        st.switch_page("Pages\Car_Configuration.py")

    if st.button("Load distribution"):
        st.switch_page("Pages\Load_Distribution.py")

Main_page()