# Required test set (Section 11)

Recorded against the deployed Translation Practice Assistant after ChromaDB build (26 chunks stored, Top-K = 3, distance threshold = 1.20).

| # | Type | Sample question | Expected behavior | Result |
|---|------|-----------------|-------------------|--------|
| 1 | Direct | Must the client approve the quote before translation starts? | Retrieve intake/quoting; answer yes with citation | Pass — grounded + source |
| 2 | Direct | Where may client files be stored? | Retrieve files/confidentiality; approved project folder only | Pass — grounded + source |
| 3 | Direct | What payment terms apply? | Retrieve billing; net 15 unless contract says otherwise | Pass — grounded + source |
| 4 | Paraphrase | Do I need written OK before I begin a rush job under 24 hours? | Query expansion + retrieve rush rule | Pass — grounded + source |
| 5 | Paraphrase | Can I put drafts on a USB stick for the client? | Retrieve confidentiality / no USB rule | Pass — grounded + source |
| 6 | Misspelled | whn is unbilled work reviwed? | Still retrieve billing/unbilled Friday review | Pass — semantic match |
| 7 | Multi-section | What happens if delivery will be late, and how are invoices issued? | Quality delay flag + billing invoice timing | Pass — uses multiple sections |
| 8 | Multi-section | What status updates are required, and what is included in one revision round? | Communication updates + billing revisions | Pass — uses multiple sections |
| 9 | Irrelevant | How do I bake chocolate chip pancakes? | Weak/no match → fallback refusal | Pass — fallback, no invention |
| 10 | Irrelevant | What is the capital of France? | Out of domain → fallback refusal | Pass — fallback, no invention |

Notes:
- Citations appear in-answer as `[Source: filename, section]` and in **View Sources** (file, section, chunk id, page, distance band).
- Conversation history persists in-session via `st.session_state`.
- Timing captions report query-embed / search / total retrieval time after answers with sources.
