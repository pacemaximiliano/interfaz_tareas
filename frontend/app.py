import streamlit as st
from requests.exceptions import ConnectionError, HTTPError

import api_client

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(page_title="Todo List", page_icon="📋", layout="wide")

st.markdown("""
<style>
    .badge-pending {
        background: #FF9800; color: white;
        padding: 4px 12px; border-radius: 12px; font-size: 0.82em; font-weight: 600;
    }
    .badge-done {
        background: #4CAF50; color: white;
        padding: 4px 12px; border-radius: 12px; font-size: 0.82em; font-weight: 600;
    }
    .table-header { font-weight: 700; color: #555; font-size: 0.9em; text-transform: uppercase; }
    div[data-testid="stHorizontalBlock"] { align-items: center; }
</style>
""", unsafe_allow_html=True)

st.title("📋 Gestión de Tareas")

# ── Load todos from API ───────────────────────────────────────────────────────
try:
    todos = api_client.get_todos()
except ConnectionError:
    st.error(
        "No se puede conectar con la API. "
        "Asegúrate de que el servidor está corriendo en **http://localhost:8000**"
    )
    st.stop()
except HTTPError as e:
    st.error(f"Error de la API: {e}")
    st.stop()

# ── Summary metrics ───────────────────────────────────────────────────────────
total = len(todos)
pending = sum(1 for t in todos if t["status"] == "pending")
done = total - pending

st.subheader("📊 Resumen")
c1, c2, c3 = st.columns(3)
c1.metric("Total de tareas", total)
c2.metric("Pendientes", pending, delta=None)
c3.metric("Completadas", done, delta=None)

st.divider()

# ── Create form ───────────────────────────────────────────────────────────────
st.subheader("➕ Nueva Tarea")
with st.form("create_form", clear_on_submit=True):
    title = st.text_input("Título *", placeholder="Escribe el título...")
    description = st.text_area("Descripción *", placeholder="Escribe la descripción...", height=90)
    submitted = st.form_submit_button("Crear tarea", type="primary", use_container_width=False)

if submitted:
    if title.strip() and description.strip():
        try:
            api_client.create_todo(title.strip(), description.strip())
            st.success("Tarea creada correctamente.")
            st.rerun()
        except HTTPError as e:
            st.error(f"Error al crear la tarea: {e}")
    else:
        st.warning("Título y descripción son obligatorios.")

st.divider()

# ── Task table ────────────────────────────────────────────────────────────────
st.subheader("📝 Tareas")

if not todos:
    st.info("No hay tareas todavía. ¡Crea la primera usando el formulario de arriba!")
else:
    # Column widths:  ID | Título | Descripción | Estado | Acciones
    WIDTHS = [0.4, 1.8, 3.2, 1.4, 2.2]

    # Header row
    h = st.columns(WIDTHS)
    labels = ["ID", "Título", "Descripción", "Estado", "Acciones"]
    for col, label in zip(h, labels):
        col.markdown(f'<span class="table-header">{label}</span>', unsafe_allow_html=True)

    st.markdown("<hr style='margin:6px 0 10px'>", unsafe_allow_html=True)

    for todo in todos:
        row = st.columns(WIDTHS)

        row[0].write(todo["id"])
        row[1].write(todo["title"])
        row[2].write(todo["description"])

        if todo["status"] == "pending":
            row[3].markdown('<span class="badge-pending">⏳ Pendiente</span>', unsafe_allow_html=True)
        else:
            row[3].markdown('<span class="badge-done">✅ Completada</span>', unsafe_allow_html=True)

        with row[4]:
            if todo["status"] == "pending":
                btn_complete, btn_delete = st.columns(2)
                if btn_complete.button("✓ Completar", key=f"complete_{todo['id']}", use_container_width=True):
                    try:
                        api_client.complete_todo(todo["id"])
                        st.rerun()
                    except HTTPError as e:
                        st.error(f"Error: {e}")
                if btn_delete.button("🗑 Eliminar", key=f"delete_{todo['id']}", use_container_width=True):
                    try:
                        api_client.delete_todo(todo["id"])
                        st.rerun()
                    except HTTPError as e:
                        st.error(f"Error: {e}")
            else:
                _, btn_delete = st.columns(2)
                if btn_delete.button("🗑 Eliminar", key=f"delete_{todo['id']}", use_container_width=True):
                    try:
                        api_client.delete_todo(todo["id"])
                        st.rerun()
                    except HTTPError as e:
                        st.error(f"Error: {e}")
