            ┌─────────────────────┐
            │   Job Description   │
            └─────────┬───────────┘
                      ↓
        ┌──────────────────────────┐
        │   JD Parser (NLP/LLM)    │
        │ - skill extraction       │
        │ - role classification    │
        └─────────┬────────────────┘
                      ↓
        ┌──────────────────────────┐
        │ Candidate Database       │
        │ (CSV / JSON / MongoDB)  │
        └─────────┬────────────────┘
                      ↓
        ┌──────────────────────────┐
        │ Matching Engine          │
        │ cosine similarity / NLP  │
        └─────────┬────────────────┘
                      ↓
        ┌──────────────────────────┐
        │ AI Chat Agent (LLM)      │
        │ interest scoring         │
        └─────────┬────────────────┘
                      ↓
        ┌──────────────────────────┐
        │ Ranking System           │
        │ final score =            │
        │ 0.7 match + 0.3 interest │
        └─────────┬────────────────┘
                      ↓
        ┌──────────────────────────┐
        │ Streamlit UI Output      │
        └──────────────────────────┘