import streamlit as st
from ai.website_generator import generate_website
from database.crud import create_project, get_projects


def dashboard():

    usuario = st.session_state.user

    st.title("🤖 AI Website Builder")

    st.write(f"Bienvenida, **{usuario.username}** 👋")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Plan", usuario.plan)

    with col2:
        st.metric("Tokens", usuario.tokens)

    with col3:
        proyectos = get_projects(usuario.id)
        st.metric("Proyectos", len(proyectos))

    st.divider()

    opcion = st.selectbox(
        "¿Qué deseas hacer?",
        [
            "Crear sitio web",
            "Generar imágenes",
            "Mis proyectos"
        ]
    )

    # -----------------------------
    # CREAR SITIO WEB
    # -----------------------------

    if opcion == "Crear sitio web":

        st.subheader("Crear un sitio web")

        prompt = st.text_area(
            "Describe el sitio que deseas"
        )

        if st.button("Generar"):

            carpeta = generate_website(
                prompt,
                usuario.username
            )

            create_project(
                "Mi Sitio",
                prompt,
                carpeta,
                usuario.id
            )

            st.success("✅ Sitio generado correctamente")

            st.write("Carpeta:", carpeta)

    # -----------------------------
    # GENERAR IMÁGENES
    # -----------------------------

    elif opcion == "Generar imágenes":

        st.info("Próximamente...")

    # -----------------------------
    # MIS PROYECTOS
    # -----------------------------

    elif opcion == "Mis proyectos":

        proyectos = get_projects(usuario.id)

        if len(proyectos) == 0:

            st.warning("Aún no has creado proyectos.")

        else:

            st.subheader("📁 Mis proyectos")

            for proyecto in proyectos:

                st.markdown(f"### {proyecto.name}")

                st.write(proyecto.description)

                st.write(f"📂 {proyecto.folder}")

                st.button(
                    "Abrir",
                    key=f"abrir_{proyecto.id}"
                )