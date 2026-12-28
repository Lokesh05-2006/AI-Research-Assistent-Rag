from sentence_transformers import SentenceTransformer
import chromadb

model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name="research_papers"
)

def store_chunks(chunks, filename):
    if not chunks:
        return 0

    ids = []
    documents = []
    metadatas = []

    for chunk in chunks:
        ids.append(f"{filename}_{chunk['chunk_id']}")
        documents.append(chunk["text"])
        metadatas.append({
            "filename": filename,
            "page": chunk["page"],
            "chunk_id": chunk["chunk_id"]
        })

    embeddings = model.encode(documents).tolist()

    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    return len(chunks)
