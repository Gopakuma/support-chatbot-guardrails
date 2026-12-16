import sys
from backend.db.queries import search_chunks
from backend.services.gemini import embed

question = " ".join(sys.argv[1:]) or "How long do refunds take?"
q_vec = embed([question])[0]

print(f"Question: {question}")
for slug, title, category, content, score in search_chunks(q_vec, top_k=3):
    print(f"  {score:.3f}  {title}  [{slug}]")