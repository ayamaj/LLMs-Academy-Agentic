"""Interface Streamlit de l'assistant Agentic RAG. Lancer avec : streamlit run app.py"""
import uuid
from pathlib import Path

import streamlit as st

from src.chunker import chunk_documents
from src.database import DB_PATH, create_database
from src.indexer import build_index, get_collection
from src.loader import load_pdfs
from src.tracing import ask_with_trace

TOOL_NAMES = {"search_documents": "📄 Documents", "query_database": "🗄️ Base SQL", "search_web": "🌐 Web"}
AGENT_NAMES = {"documents": "📄 Agent Documents", "sql": "🗄️ Agent SQL", "web": "🌐 Agent Web"}
ARCHITECTURES = ["Agent unique", "Multi-agent (superviseur)"]
SOURCE_ICONS = {"document": "📄", "sql": "🗄️", "web": "🌐"}

st.set_page_config(page_title="LLMs Academy", page_icon="🎓")
# Style de la page ; les couleurs générales sont dans .streamlit/config.toml
st.markdown("""<style>
[data-testid="stHeader"] {background: #321E21;}
[data-testid="stHeader"]::before {content: "Documents, base SQL et Web sur les grands modèles de langage"; position: absolute;
    inset: 0; display: flex; align-items: center; justify-content: center; color: #FFFFFF; font-size: 0.9rem;}
[data-testid="stHeader"] button, [data-testid="stHeader"] [data-testid="stIconMaterial"] {color: #FFFFFF;}
h1.logo {color: #E5677F; font-size: 3rem; font-weight: 800; letter-spacing: -0.05em; padding: 0;}
[data-testid="stChatMessage"] {border: 1px solid #EAD9DB; background: #FFFFFF; padding: 1rem;}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {background: #FBDFE3; border-color: #FBDFE3;}
[class*="st-key-sources"] ul {display: flex; flex-wrap: wrap; gap: 0.5rem; padding: 0; margin: 0 0 1rem;}
[class*="st-key-sources"] li {list-style: none; border: 1px solid #A86A72; border-radius: 4px; padding: 0.1rem 0.6rem;
    margin: 0; font-size: 0.9rem;}
</style>""", unsafe_allow_html=True)
st.markdown('<h1 class="logo">llms academy.</h1>', unsafe_allow_html=True)
st.caption("Assistant Agentic RAG sur les grands modèles de langage")


@st.cache_resource(show_spinner="Préparation des données...")
def prepare_data():
    """Construit l'index des documents et la base SQL au premier lancement."""
    if not Path(DB_PATH).exists():
        create_database()
    try:
        count = get_collection().count()
    except Exception:
        count = 0
    return count or build_index(chunk_documents(load_pdfs())).count()


def text(value):
    """Protège le signe $, que Streamlit prend sinon pour une formule mathématique."""
    return value.replace("$", "\\$")


def show_step(step):
    """Affiche une étape : tâche confiée, action, observation, rapport ou vérification."""
    if step["type"] == "delegation":
        st.markdown("**🧭 Superviseur : tâches confiées**")
        st.markdown(text("\n".join(f"- {AGENT_NAMES[a['agent']]} : {a['task']}" for a in step["assignments"])))
    elif step["type"] == "report":
        st.markdown(f"**📝 Rapport : {AGENT_NAMES[step['agent']]}**")
        st.markdown(text(step["content"]))
    elif step["type"] == "action":
        st.markdown(f"**➡️ Action : {TOOL_NAMES.get(step['tool'], step['tool'])}**")
        st.markdown(text(" ; ".join(str(v) for v in step["input"].values())))
    elif step["type"] == "observation":
        st.markdown(f"**👁️ Observation : {TOOL_NAMES.get(step['tool'], step['tool'])}**")
        data = step["data"]
        if step["tool"] == "query_database" and data and data.get("rows"):
            st.code(data["sql"], language="sql", wrap_lines=True)
            st.dataframe([dict(zip(data["columns"], row)) for row in data["rows"]], hide_index=True)
        else:
            st.text(step["content"][:1500] + ("..." if len(step["content"]) > 1500 else ""))
    else:
        icon = "✅" if step["verdict"] == "ok" else "🔁"
        st.markdown(text(f"**{icon} Vérification : {step['verdict']}** {step['problem']}"))


def show_trace(trace):
    """Affiche la réponse, ses sources, ses mesures et le détail des étapes."""
    if trace["error"]:
        st.error(trace["answer"])
        with st.expander("Détail de l'erreur"):
            st.text(trace["error"])
    else:
        st.markdown(text(trace["answer"]))
    if trace["verdict"] not in (None, "ok"):
        st.warning("Cette réponse n'a pas pu être entièrement vérifiée. Contrôle les sources.")
    if trace["sources"]:
        st.markdown("**📚 Sources citées :**")
        lines = []
        for s in trace["sources"]:
            label = f"[{s['label']}]({s['url']}), consulté le {s['date']}" if s["type"] == "web" else s["label"]
            lines.append(f"- {SOURCE_ICONS[s['type']]} {text(label)}")
        with st.container(key="sources_" + "".join(c for c in trace["date"] if c.isdigit())):
            st.markdown("\n".join(lines))  # affichées comme des étiquettes par le style de la page
    if trace["steps"]:
        with st.expander(f"🔍 Étapes de l'agent ({len(trace['steps'])})"):
            for step in trace["steps"]:
                show_step(step)
    st.caption(
        f"⏱️ {trace['seconds']} s · 🤖 {trace['llm_calls']} appels au LLM · "
        f"🔢 {trace['input_tokens']} tokens en entrée, {trace['output_tokens']} en sortie"
    )


def new_conversation():
    st.session_state.traces = []
    st.session_state.thread_id = str(uuid.uuid4())  # nouvel identifiant = nouvelle mémoire


if "traces" not in st.session_state:
    new_conversation()

chunks = prepare_data()

with st.sidebar:
    st.header("🏗️ Architecture")
    # Chaque architecture a sa propre mémoire : en changer démarre une nouvelle conversation
    architecture = st.radio("Architecture", ARCHITECTURES, label_visibility="collapsed", on_change=new_conversation)
    st.header("💬 Conversation")
    st.button("Nouvelle conversation", type="primary", on_click=new_conversation, width="stretch")
    st.header("🧰 Sources disponibles")
    st.markdown(f"- 📄 Documents : {chunks} extraits\n- 🗄️ Base SQL : entreprises, modèles, tarifs\n- 🌐 Web : Tavily")
    st.header("💡 Exemples")
    st.markdown(
        "- Qu'est-ce que l'IA constitutionnelle ?\n"
        "- Quel est le modèle le moins cher en entrée ?\n"
        "- Qui a fondé DeepSeek et combien coûte son modèle le moins cher ?"
    )

for trace in st.session_state.traces:
    with st.chat_message("user"):
        st.markdown(text(trace["question"]))
    with st.chat_message("assistant"):
        show_trace(trace)

if question := st.chat_input("Pose ta question sur les LLMs..."):
    with st.chat_message("user"):
        st.markdown(text(question))
    with st.chat_message("assistant"):
        with st.spinner("L'agent cherche et vérifie sa réponse..."):
            trace = ask_with_trace(question, st.session_state.thread_id, multi=architecture == ARCHITECTURES[1])
        show_trace(trace)
    st.session_state.traces.append(trace)
