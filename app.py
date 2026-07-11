import streamlit as st

from users.dashboard import dashboard
from auth.login import login
from auth.register import register

st.set_page_config(
    page_title="AI Website Builder",
    layout="wide"
)

if "user" not in st.session_state:
    st.session_state.user = None


if st.session_state.user is None:

    opcion = st.sidebar.radio(
        "Menú",
        [
            "Login",
            "Registro"
        ]
    )

    if opcion == "Login":
        login()

    else:
        register()

else:

    

    if st.sidebar.button("Cerrar sesión"):

        st.session_state.user = None
        st.rerun()

    opcion = dashboard()

   