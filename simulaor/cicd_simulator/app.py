import streamlit as st
from backend.cicd_engine import CICDEngine

# Initialize the CI/CD engine in session state
if "engine" not in st.session_state:
    st.session_state.engine = CICDEngine()

# Set up the page layout
st.set_page_config(layout="wide")

# Section 1 — 🖥️ Panel de Agentes (Agent Status)
st.header("Agentes de Ejecución")
agents = st.session_state.engine.agent_pool.get_all_agents()
for agent in agents:
    status_icon = "🟢" if agent.status == "idle" else "🔴"
    st.metric(label=agent.name, value=status_icon)

# Section 2 — 📥 Cola de Jobs (Job Queue)
st.header("Cola de Compilación")
with st.form(key='job_form'):
    developer = st.text_input("Nombre del desarrollador")
    repo = st.text_input("Repositorio")
    branch = st.selectbox("Rama", options=["main", "develop", "feature", "hotfix"])
    submit_button = st.form_submit_button("Encolar Job")
    if submit_button:
        job = st.session_state.engine.submit_job(developer, repo, branch)
        st.success(f"Job encolado: {job.job_id}")

if st.button("⚡ Procesar Siguiente Job"):
    result = st.session_state.engine.process_next_job()
    if result:
        st.success(f"Job procesado: {result['job'].job_id}")
    else:
        st.error("No hay jobs en la cola.")

# Section 3 — 🔄 Pipeline de Stages (Singly Linked List Visualization)
st.header("Etapas del Pipeline")
stages = st.session_state.engine.pipeline.get_stages_as_list()
for stage in stages:
    status_icon = "⏳" if stage.status == "pending" else "🔄" if stage.status == "running" else "✅" if stage.status == "success" else "❌"
    st.markdown(f"{stage.name} {status_icon} → ", unsafe_allow_html=True)

# Section 4 — 📦 Control de Versiones y Rollback (Stack)
st.header("Versiones en Producción")
current_version = st.session_state.engine.deployment_stack.peek()
st.info(f"Versión actual: {current_version.version}")
version_history = st.session_state.engine.deployment_stack.get_all()
st.table(version_history)

if st.button("🚨 Rollback de Emergencia"):
    restored_version = st.session_state.engine.emergency_rollback()
    st.warning(f"Versión restaurada: {restored_version.version}")

# Section 5 — 📋 Visor de Logs (Log List)
st.header("Consola de Logs")
log_level_filter = st.selectbox("Filtrar por nivel", options=["Todos", "INFO", "WARNING", "ERROR", "SUCCESS"])
search_keyword = st.text_input("Buscar en logs...")
logs = st.session_state.engine.log_manager.get_all_logs()

# Display logs with filtering
for log in logs:
    if log_level_filter == "Todos" or log.level == log_level_filter:
        st.markdown(f"[{log.timestamp.strftime('%H:%M:%S')}] [{log.level}] [{log.stage}] {log.message}")

if st.button("🗑️ Limpiar Logs"):
    st.session_state.engine.log_manager.clear()
    st.success("Logs limpiados.")