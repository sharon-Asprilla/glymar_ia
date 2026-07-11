import streamlit as st

from database.crud import login_user

def login():

    st.header("Iniciar sesión")

    email = st.text_input("Correo")

    password = st.text_input(
        "Contraseña",
        type="password"
    )

    if st.button("Entrar"):

        user = login_user(email, password)

        if user:

            st.session_state.user = user

            st.success("Bienvenido")

            st.rerun()

        else:

            st.error("Correo o contraseña incorrectos")