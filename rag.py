
import os
import chromadb
from sentence_transformers import SentenceTransformer

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_DIR = os.path.join(BASE_DIR, "database")

print("Loading embedding model...")

model = SentenceTransformer(
    "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)

client = chromadb.PersistentClient(path=DATABASE_DIR)

collection = client.get_collection(
    name="university_admissions"
)

print("Database connected!")
print("Available chunks:", collection.count())


def search_documents(question):

    total_chunks = collection.count()

    if total_chunks == 0:
        return "No documents available."

    question_embedding = model.encode(question).tolist()

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=1,
        include=["documents", "metadatas", "distances"]
    )

    documents = results["documents"][0]
    metadata = results["metadatas"][0]

    if not documents:
        return "No relevant information found."

    document = documents[0]
    info = metadata[0]

    return (
        "\nRELEVANT INFORMATION\n"
        "-------------------------\n"
        f"Source: {info['source']}\n"
        f"Page: {info['page']}\n"
        f"Information: {document}\n"
    )


if __name__ == "__main__":

    print("\nUNIVERSITY ADMISSIONS SEARCH")

    while True:

        question = input(
            "\nEnter your question (or type exit): "
        ).strip()

        if question.lower() == "exit":
            break

        if not question:
            print("Please enter a question.")
            continue

        answer = search_documents(question)

        print(answer)
