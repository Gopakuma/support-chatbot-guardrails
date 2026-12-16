from backend.config import HELP_CENTER_DIR
from backend.db.queries import init_db, replace_all_chunks
from backend.services.gemini import embed_many
from backend.services.ingestion import load_articles, split_article


def main():
    articles = load_articles(HELP_CENTER_DIR)
    print(f"Loaded {len(articles)} articles")

    records = []
    for article in articles:
        for i, chunk in enumerate(split_article(article["body"])):
            records.append({**article, "chunk_index": i, "content": chunk})
    print(f"Split into {len(records)} chunks")

    texts = [
        f'{r["title"]} ({r["category"]})\n\n{r["content"]}' for r in records]
    vectors = embed_many(texts)

    init_db()
    rows = [
        (r["slug"], r["title"], r["category"], r["chunk_index"], r["content"], v)
        for r, v in zip(records, vectors)
    ]
    stored = replace_all_chunks(rows)
    print(f"Stored {stored} chunks in the database")


if __name__ == "__main__":
    main()
