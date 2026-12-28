from modules.embedding_storage import model, collection

def search_documents(query, top_k=5):
    query_embedding = model.encode([query]).tolist()

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=min(top_k, collection.count())
    )

    retrieved_chunks = []

    if results["documents"] and results["documents"][0]:
        for i, document in enumerate(results["documents"][0]):
            retrieved_chunks.append({
                "text": document,
                "filename": results["metadatas"][0][i]["filename"],
                "page": results["metadatas"][0][i]["page"],
                "chunk_id": results["metadatas"][0][i]["chunk_id"],
                "distance": results["distances"][0][i]
            })

    return retrieved_chunks
