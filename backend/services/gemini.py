import time
import httpx
from backend.config import API_KEY, BASE_URL, EMBED_DIM, EMBED_MODEL, GEN_MODEL


def post(url, payload):
    if not API_KEY:
        raise RuntimeError("GEMINI_API_KEY is missing. Add it to your .env file.")
    headers = {"x-goog-api-key": API_KEY, "Content-Type": "application/json"}
    for attempt in range(4):
        r = httpx.post(url, headers=headers, json=payload, timeout=30)
        if r.status_code in (429, 503):
            time.sleep(2 ** attempt)
            continue
        break
    r.raise_for_status()
    return r.json()


def embed(texts):
    payload = {
        "requests": [
            {
                "model": f"models/{EMBED_MODEL}",
                "content": {"parts": [{"text": t}]},
                "outputDimensionality": EMBED_DIM,
            }
            for t in texts
        ]
    }
    data = post(f"{BASE_URL}/{EMBED_MODEL}:batchEmbedContents", payload)
    return [e["values"][:EMBED_DIM] for e in data["embeddings"]]


def embed_many(texts, batch=50):
    vectors = []
    for i in range(0, len(texts), batch):
        vectors.extend(embed(texts[i:i + batch]))
    return vectors


def generate(prompt, system=None, max_tokens=400, temperature=0.2):
    payload = {
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {"maxOutputTokens": max_tokens, "temperature": temperature},
    }
    if system:
        payload["systemInstruction"] = {"parts": [{"text": system}]}
    data = post(f"{BASE_URL}/{GEN_MODEL}:generateContent", payload)
    try:
        return data["candidates"][0]["content"]["parts"][0]["text"].strip()
    except (KeyError, IndexError):
        return ""