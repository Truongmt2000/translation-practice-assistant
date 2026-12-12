# Translation Practice Assistant (RAG)

Streamlit RAG knowledge assistant for a small translation practice. It answers questions about quoting, files, quality, billing, and client communication using only the approved handbook `.txt` documents.

**Live app:** https://translation-practice-assistant-wgsi9deqxcdcbwdqznwrkf.streamlit.app/

**Purpose / identity:** help a translator follow in-house handbook rules.  
**Knowledge base:** five handbook `.txt` sections (intake, files, quality, billing, communication).  
**Assistant role:** operations assistant that answers only from retrieved handbook context and refuses unsupported invention.

## Architecture (full RAG pipeline)

```text
Documents (.txt)
  → Load (UTF-8 read + section parse + load errors)
  → Clean (whitespace, page numbers, headers/source noise)
  → Chunk (size 450, overlap 80, metadata: source/section/page/id)
  → Embed once (OpenAI text-embedding-3-small)
  → Store persistently (ChromaDB ./capstone_chroma_db)
  → User question
  → Query embed (+ light query expansion for paraphrases)
  → Semantic search Top-K = 3
  → Distance bands + threshold filter (≤ 1.20)
  → Merge accepted context
  → Grounded system prompt
  → OpenAI LLM (gpt-5-mini)
  → Answer with [Source: file, section] citations
  → Streamlit chat + View Sources expander
```

| Stage | What happens |
|-------|----------------|
| Load | Read `01_`–`05_` handbook files; capture read/empty-file errors without crashing |
| Clean | Strip handbook title noise, page-number-only lines, `Source:` lines; normalize whitespace/breaks |
| Chunk | Paragraph-aware split with 450-char size and 80-char overlap so boundary sentences survive |
| Embed / Store | Embed each chunk once on **Build / refresh**; upsert into persistent ChromaDB with metadata |
| Query | Embed only the user question (not the whole corpus again) |
| Retrieve / Filter | Top-K=3; band distances; accept only distance ≤ 1.20; else safe fallback |
| Generate / Cite | LLM sees question + retrieved context + guard rails; cites source file/section |
| UI | `st.chat_input` / `st.chat_message`, session history, sidebar metrics, View Sources |

## Repository contents

| Path | Role |
|------|------|
| `app.py` | Streamlit UI, embeddings, ChromaDB retrieval, grounded generation, citations, chat history |
| `document_processing.py` | Document load / clean / chunk utilities |
| `requirements.txt` | Python dependencies for Streamlit Cloud / local run |
| `01_*.txt` … `05_*.txt` | Approved knowledge-base handbook sections (≥4 required) |
| `.gitignore` | Excludes secrets, local ChromaDB, virtualenvs |
| `TESTING.md` | Required 10-question test plan |
| `submission/` | Canvas upload package (PDF report + code zip) |

## Requirements

```text
streamlit
openai
chromadb
pandas
numpy
```

## Secrets (do not commit)

```toml
OPENAI_API_KEY = "sk-proj-..."
```

Never commit `.streamlit/secrets.toml`, `.env`, API keys, or passwords.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

1. Confirm the sidebar shows an API key loaded from secrets.
2. Click **Build / refresh knowledge base** once.
3. Ask handbook questions. Answers cite sources; chat history stays in the session.

## Deployment (Streamlit Community Cloud)

1. App points at this GitHub repo, main file `app.py`, branch with the latest RAG code.
2. Add `OPENAI_API_KEY` under **Settings → Secrets**.
3. Keep the app **public**.
4. Build the knowledge base once after deploy, then verify retrieval + citations.
