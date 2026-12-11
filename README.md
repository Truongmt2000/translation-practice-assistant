# Translation Practice Assistant (RAG)

Streamlit RAG knowledge assistant for a small translation practice. It answers questions about quoting, files, quality, billing, and client communication using only the approved handbook `.txt` documents.

**Live app:** https://translation-practice-assistant-ulpzunrrtpfjaom7ne4nws.streamlit.app/

## Repository contents

| Path | Role |
|------|------|
| `app.py` | Streamlit UI, embeddings, ChromaDB retrieval, grounded generation, citations, chat history |
| `document_processing.py` | Document load / clean / chunk utilities |
| `requirements.txt` | Python dependencies for Streamlit Cloud / local run |
| `01_*.txt` … `05_*.txt` | Approved knowledge-base handbook sections |
| `.gitignore` | Excludes secrets, local ChromaDB, virtualenvs |
| `submission/` | Canvas upload package (PDF report + code zip) |

Optional static practice UI (`index.html`, `app.js`, `styles.css`) is separate from the RAG Streamlit app.

## Requirements

```text
streamlit
openai
chromadb
pandas
numpy
```

## Secrets (do not commit)

Put the OpenAI key only in Streamlit secrets (local or Cloud). Exact TOML:

```toml
OPENAI_API_KEY = "sk-proj-..."
```

On Streamlit Community Cloud after changing Secrets:

1. Click **Save**
2. App menu **⋮ → Reboot app** (required — old/expired keys stay active until reboot)
3. Hard-refresh the browser tab

If OpenAI returns **401 / expired**, create a **new** key at https://platform.openai.com/api-keys (do not reuse the old one), paste it into Secrets, Save, then Reboot again.

Never commit `.streamlit/secrets.toml`, `.env`, API keys, or passwords.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

1. Confirm the sidebar shows an API key loaded from secrets.
2. Click **Build / refresh knowledge base**.
3. Ask handbook questions. Answers cite sources; chat history stays in the session.

## Deployment (Streamlit Community Cloud)

1. App points at this GitHub repo, main file `app.py`.
2. Add `OPENAI_API_KEY` under **Settings → Secrets**.
3. Keep the app **public** so the submitted URL works without login.
4. After deploy, open the public URL, build the knowledge base once, then test retrieval + citations.

## Knowledge base

Five approved handbook files:

- `01_intake_and_quoting.txt`
- `02_files_and_confidentiality.txt`
- `03_quality_and_delivery.txt`
- `04_billing_and_revisions.txt`
- `05_client_communication.txt`
