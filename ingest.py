import os
import chromadb
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer

# Project folders
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOCUMENTS_DIR = os.path.join(BASE_DIR, "documents")
DATABASE_DIR = os.path.join(BASE_DIR, "database")

# Multilingual embedding model
print("Loading multilingual embedding model...")

model = SentenceTransformer(
    "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)

# Create local ChromaDB database
client = chromadb.PersistentClient(path=DATABASE_DIR)

collection = client.get_or_create_collection(
    name="university_admissions"
)

def split_text(text, chunk_size=500, overlap=80):
    words = text.split()
    chunks = []

    start = 0
    while start < len(words):
        end = min(start + chunk_size, len(words))
        chunks.append(" ".join(words[start:end]))

        if end == len(words):
            break

        start = end - overlap

    return chunks


def process_documents():

    files = [
        f for f in os.listdir(DOCUMENTS_DIR)
        if f.lower().endswith(".pdf")
    ]

    if not files:
        print("No PDF documents found!")
        return

    for filename in files:

        filepath = os.path.join(DOCUMENTS_DIR, filename)
        reader = PdfReader(filepath)

        for page_number, page in enumerate(reader.pages, start=1):

            text = page.extract_text() or ""

            if not text.strip():
                continue

            chunks = split_text(text)

            for chunk_number, chunk in enumerate(chunks):

                unique_id = f"{filename}_{page_number}_{chunk_number}"

                embedding = model.encode(chunk).tolist()

                collection.upsert(
                    ids=[unique_id],
                    documents=[chunk],
                    embeddings=[embedding],
                    metadatas=[{
                        "source": filename,
                        "page": page_number
                    }]
                )

        print(f"Processed: {filename}")

    print("Document processing completed!")


if __name__ == "__main__":
    process_documents()
