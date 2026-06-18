# Conoce a Óscar

Aplicación sencilla en Python con Streamlit para crear un chatbot personal
orientado a recruiters. El asistente responde sobre el perfil profesional de
Óscar Fernández-Chinchilla usando exclusivamente la información incluida en
`data/oscar_profile.md`.

## Estructura

```text
.
+-- app.py
+-- requirements.txt
+-- README.md
+-- .streamlit/
|   +-- secrets.toml.example
+-- data/
    +-- oscar_profile.md
```

## Configuración del perfil

Edita `data/oscar_profile.md` y sustituye el contenido placeholder por la
información real que quieras que use el chatbot: experiencia, formación,
tecnologías, proyectos, objetivos y cualquier otro dato profesional relevante.

El asistente está instruido para no inventar información. Si algo no aparece en
ese archivo, responderá que no tiene esa información en el perfil proporcionado.

## Ejecutar en local

1. Instala dependencias:

```bash
pip install -r requirements.txt
```

2. Crea el archivo de secretos local:

```bash
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
```

En Windows PowerShell también puedes usar:

```powershell
Copy-Item .streamlit/secrets.toml.example .streamlit/secrets.toml
```

3. Edita `.streamlit/secrets.toml` y añade tu clave:

```toml
OPENAI_API_KEY = "tu_api_key_aqui"
```

4. Lanza la aplicación:

```bash
streamlit run app.py
```

## Usar una API compatible con OpenAI

La app usa el SDK oficial de OpenAI. Si quieres conectar un proveedor compatible
con la API de OpenAI, configura también la URL base y el modelo en
`.streamlit/secrets.toml`:

```toml
OPENAI_API_KEY = "tu_api_key_aqui"
OPENAI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"
OPENAI_MODEL = "gemini-2.5-flash"
```

No subas claves reales al repositorio.

## Despliegue en Streamlit Community Cloud

1. Sube el repositorio a GitHub.
2. En Streamlit Community Cloud, crea una nueva app apuntando a `app.py`.
3. En la sección de secretos de Streamlit, añade:

```toml
OPENAI_API_KEY = "tu_api_key_aqui"
```

Si usas un proveedor compatible con OpenAI, añade también `OPENAI_BASE_URL` y
`OPENAI_MODEL`.

4. Despliega la app.

## Notas

- No usa bases de datos.
- El historial de conversación se guarda con `st.session_state`.
- El archivo `data/oscar_profile.md` es la única fuente de información del
  asistente.
