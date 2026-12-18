from rag.document_loader import load_documents
from rag.chunker import create_chunks
from rag.embeddings import generate_embeddings, save_embeddings


def main():

    # Load all Markdown documents
    documents = load_documents()
    print(f"Loaded documents: {len(documents)}")

    # Create overlapping chunks
    chunks = create_chunks(
        documents,
        chunk_size=800,
        overlap=150
    )
    print(f"Created chunks: {len(chunks)}")

    # Generate embeddings for all chunks
    texts = [chunk["text"] for chunk in chunks]

    print("Generating embeddings...")
    embeddings = generate_embeddings(texts)

    # Save chunks and embeddings
    save_embeddings(chunks, embeddings)


if __name__ == "__main__":
    main()