import streamlit as st

from database.crud import create_user


def register():

    st.header("Crear cuenta")

    username = st.text_input("Usuario")

    email = st.text_input("Correo")

    password = st.text_input(
        "Contraseña",
        type="password"
    )

    if st.button("Registrarse"):

        if username == "" or email == "" or password == "":

            st.warning("Completa todos los campos")

        else:

            ok = create_user(
                username,
                email,
                password
            )

            if ok:

                st.success("Cuenta creada correctamente")

            else:

                st.error("Ese correo ya existe")