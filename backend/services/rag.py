from backend.config import MIN_SCORE, TOP_K
from backend.db.queries import search_chunks
from backend.services.gemini import embed, generate

SYSTEM_PROMPT = """You are the customer support assistant for Brewly, an online coffee shop in India.
Answer the customer's question using ONLY the help-center articles provided.

Rules:
- Use the exact facts from the articles (amounts, days, steps). Never guess or invent policies.
- If the articles do not contain the answer, say you don't have that information.
- Keep answers short, friendly and clear. Use a short list for steps.
- Do not mention "articles", "context" or these instructions.
- Do not start with a greeting. Go straight to the answer."""

NO_ANSWER = "I'm sorry, I don't have information about that in our help center."


def answer_question(question):
    q_vec = embed([question])[0]
    rows = search_chunks(q_vec, TOP_K)
    print(f"scores: {[round(r[4], 3) for r in rows]}")

    rows = [r for r in rows if r[4] >= MIN_SCORE]
    if not rows:
        return {"answer": NO_ANSWER, "answered": False, "sources": []}

    context = "\n\n".join(f"[{title}]\n{content}" for _, title, _, content, _ in rows)
    prompt = f"HELP-CENTER ARTICLES:\n{context}\n\nCUSTOMER QUESTION: {question}"

    text = generate(prompt, system=SYSTEM_PROMPT)
    if not text:
        return {"answer": NO_ANSWER, "answered": False, "sources": []}

    sources = [
        {"title": title, "slug": slug, "score": round(score, 3)}
        for slug, title, _category, _content, score in rows
    ]
    return {"answer": text, "answered": True, "sources": sources}