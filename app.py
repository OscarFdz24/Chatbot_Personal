from pathlib import Path

import streamlit as st
from openai import OpenAI


APP_TITLE = "Conoce a Óscar"
PROFILE_PATH = Path("data/oscar_profile.md")
DEFAULT_MODEL = "gpt-4o-mini"


st.set_page_config(
    page_title=APP_TITLE,
    page_icon="OF",
    layout="centered",
    initial_sidebar_state="expanded",
)


def apply_styles() -> None:
    st.markdown(
        """
        <style>
            :root {
                --bg: #080d14;
                --surface: #101823;
                --surface-elevated: #151f2d;
                --surface-muted: #1b2635;
                --border: #263548;
                --border-strong: #35536b;
                --text: #e7edf5;
                --text-muted: #a8b5c7;
                --accent: #2dd4bf;
                --accent-2: #38bdf8;
                --accent-soft: rgba(45, 212, 191, 0.12);
                --warning-bg: #2a2314;
                --warning-border: #9a6a16;
                --warning-text: #ffe6a8;
            }

            .stApp {
                background:
                    radial-gradient(circle at 18% 0%, rgba(45, 212, 191, 0.18), transparent 27rem),
                    radial-gradient(circle at 82% 18%, rgba(56, 189, 248, 0.13), transparent 30rem),
                    linear-gradient(180deg, #080d14 0%, #0c121c 52%, #080d14 100%);
                color: var(--text);
            }

            .stApp, .stApp p, .stApp span, .stApp li, .stApp label {
                color: var(--text);
            }

            .main .block-container {
                max-width: 880px;
                padding-top: 2.5rem;
                padding-bottom: 3rem;
            }

            [data-testid="stSidebar"] {
                background: linear-gradient(180deg, #090f18 0%, #0d1520 100%);
                border-right: 1px solid var(--border);
            }

            [data-testid="stSidebar"] * {
                color: var(--text) !important;
                opacity: 1 !important;
            }

            [data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
                color: var(--text-muted) !important;
            }

            [data-testid="stSidebar"] [data-testid="stAlert"] {
                background: rgba(56, 189, 248, 0.11);
                border: 1px solid rgba(56, 189, 248, 0.28);
            }

            .hero {
                padding: 1.35rem 1.4rem;
                border: 1px solid var(--border);
                border-radius: 8px;
                background:
                    linear-gradient(135deg, rgba(21, 31, 45, 0.96), rgba(12, 18, 28, 0.94)),
                    linear-gradient(90deg, rgba(45, 212, 191, 0.18), rgba(56, 189, 248, 0.12));
                box-shadow: 0 22px 60px rgba(0, 0, 0, 0.36);
                margin-bottom: 1.25rem;
            }

            .hero h1 {
                margin: 0;
                font-size: 2.4rem;
                line-height: 1.1;
                letter-spacing: 0;
                color: #f8fbff;
            }

            .hero p {
                margin: 0.65rem 0 0;
                color: var(--text-muted);
                font-size: 1.02rem;
            }

            .notice {
                padding: 0.85rem 1rem;
                border: 1px solid rgba(45, 212, 191, 0.38);
                border-radius: 8px;
                background: var(--accent-soft);
                color: #cafdf5;
                font-size: 0.95rem;
                margin-bottom: 1rem;
            }

            .missing {
                padding: 1rem;
                border: 1px solid var(--warning-border);
                border-radius: 8px;
                background: var(--warning-bg);
                color: var(--warning-text);
            }

            .stChatMessage {
                border-radius: 8px;
                border: 1px solid rgba(53, 83, 107, 0.78);
                background: rgba(16, 24, 35, 0.92);
                color: var(--text);
                opacity: 1;
                box-shadow: 0 10px 28px rgba(0, 0, 0, 0.22);
            }

            .stChatMessage * {
                color: var(--text) !important;
                opacity: 1 !important;
            }

            [data-testid="stAlert"] {
                border-radius: 8px;
                background: var(--warning-bg);
                border: 1px solid var(--warning-border);
            }

            [data-testid="stAlert"] * {
                color: var(--warning-text) !important;
                opacity: 1 !important;
            }

            [data-testid="stBottomBlockContainer"] {
                background: linear-gradient(180deg, rgba(8, 13, 20, 0), rgba(8, 13, 20, 0.94) 42%) !important;
                padding-bottom: 1rem;
            }

            [data-testid="stChatInput"] {
                background: #111a26 !important;
                border: 1px solid var(--border-strong) !important;
                border-radius: 8px !important;
                box-shadow: 0 16px 40px rgba(0, 0, 0, 0.34);
            }

            [data-testid="stChatInput"] textarea {
                color: var(--text) !important;
            }

            [data-testid="stChatInput"] textarea::placeholder {
                color: var(--text-muted) !important;
                opacity: 1 !important;
            }

            .stButton > button {
                border-radius: 8px;
                border: 1px solid var(--border);
                background: #111a26;
                color: var(--text);
            }

            .stButton > button:hover {
                border-color: var(--accent);
                color: var(--accent);
                background: rgba(45, 212, 191, 0.08);
            }

            code {
                color: #8be9df !important;
                background: rgba(45, 212, 191, 0.11) !important;
                border: 1px solid rgba(45, 212, 191, 0.18);
                border-radius: 6px;
            }

            @media (max-width: 640px) {
                .main .block-container {
                    padding-top: 1.4rem;
                    padding-left: 1rem;
                    padding-right: 1rem;
                }

                .hero {
                    padding: 1.05rem;
                }

                .hero h1 {
                    font-size: 1.9rem;
                }
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def load_profile() -> str | None:
    if not PROFILE_PATH.exists():
        return None

    profile = PROFILE_PATH.read_text(encoding="utf-8").strip()
    return profile or None


def get_secret(name: str, default: str | None = None) -> str | None:
    try:
        return st.secrets[name]
    except (KeyError, FileNotFoundError):
        return default
    except Exception:
        return default


def build_client() -> OpenAI | None:
    api_key = get_secret("OPENAI_API_KEY")
    if not api_key:
        return None

    base_url = get_secret("OPENAI_BASE_URL")
    if base_url:
        return OpenAI(api_key=api_key, base_url=base_url)

    return OpenAI(api_key=api_key)


def build_system_prompt(profile: str) -> str:
    return f"""
Eres un chatbot profesional sobre Óscar Fernández-Chinchilla para recruiters.

Reglas obligatorias:
- Responde de forma clara, breve y orientada a recruiters.
- Usa exclusivamente la información incluida en el perfil proporcionado.
- No inventes experiencia, tecnologías, empresas, fechas, resultados ni logros.
- Si la respuesta no está en el perfil o no hay información suficiente, responde:
  "No tengo esa información en el perfil proporcionado."
- Si la pregunta es ambigua, pide una aclaración breve.
- Responde en el idioma de la pregunta.

Perfil proporcionado:
---
{profile}
---
""".strip()


def ask_model(client: OpenAI, profile: str, user_prompt: str) -> str:
    model = get_secret("OPENAI_MODEL", DEFAULT_MODEL)
    messages = [{"role": "system", "content": build_system_prompt(profile)}]
    messages.extend(st.session_state.messages)
    messages.append({"role": "user", "content": user_prompt})

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0.2,
        max_tokens=450,
    )

    content = response.choices[0].message.content
    return content.strip() if content else "No tengo esa información en el perfil proporcionado."


def initialize_state() -> None:
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": (
                    "Hola. Soy el asistente de Óscar. Puedes preguntarme por su perfil, "
                    "experiencia, formación, tecnologías, proyectos u objetivos."
                ),
            }
        ]


def render_sidebar() -> None:
    with st.sidebar:
        st.markdown("### Sobre la app")
        st.write(
            "Chatbot personal para recruiters que responde usando el perfil "
            "profesional proporcionado por Óscar."
        )

        st.markdown("### Ejemplos")
        example_questions = [
            "¿Qué experiencia tiene Óscar?",
            "¿Qué tecnologías domina?",
            "¿Qué proyectos ha desarrollado?",
            "¿Cuál es su formación?",
            "¿Qué tipo de oportunidades busca?",
        ]
        for question in example_questions:
            st.caption(f"- {question}")

        st.markdown("### Aviso")
        st.info(
            "Las respuestas se basan solo en la información proporcionada por Óscar "
            "en `data/oscar_profile.md`."
        )

        if st.button("Limpiar conversación", use_container_width=True):
            st.session_state.messages = []
            st.rerun()


def render_header() -> None:
    st.markdown(
        """
        <div class="hero">
            <h1>Conoce a Óscar</h1>
            <p>Pregunta sobre mi perfil, proyectos, experiencia o tecnologías.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def main() -> None:
    apply_styles()
    initialize_state()
    render_sidebar()
    render_header()

    profile = load_profile()
    client = build_client()

    if profile is None:
        st.markdown(
            """
            <div class="missing">
                Falta crear el archivo <strong>data/oscar_profile.md</strong> con la
                información profesional que debe usar el chatbot.
            </div>
            """,
            unsafe_allow_html=True,
        )
        return

    if client is None:
        st.warning(
            "Falta configurar `OPENAI_API_KEY` en `.streamlit/secrets.toml` "
            "o en los secretos de Streamlit Community Cloud."
        )

    st.markdown(
        '<div class="notice">Respondo solo con la información incluida en el perfil proporcionado.</div>',
        unsafe_allow_html=True,
    )

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_prompt = st.chat_input("Escribe tu pregunta sobre Óscar...")
    if not user_prompt:
        return

    st.session_state.messages.append({"role": "user", "content": user_prompt})
    with st.chat_message("user"):
        st.markdown(user_prompt)

    with st.chat_message("assistant"):
        if client is None:
            answer = "No puedo responder hasta que se configure la API key."
            st.markdown(answer)
        else:
            with st.spinner("Consultando el perfil..."):
                try:
                    answer = ask_model(client, profile, user_prompt)
                    st.markdown(answer)
                except Exception as exc:
                    answer = (
                        "No he podido consultar el modelo. Revisa la configuración "
                        "de la API key, el modelo y la URL base."
                    )
                    st.error(answer)
                    st.caption(str(exc))

    st.session_state.messages.append({"role": "assistant", "content": answer})


if __name__ == "__main__":
    main()
