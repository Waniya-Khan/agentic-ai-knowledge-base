
import sys

from rag.retriever import retrieve_documents
from rag.generator import generate_answer


MIN_SIMILARITY = 0.50


def main():

    if len(sys.argv) < 2:
        print('Usage: uv run ask.py "Your question"')
        return

    question = " ".join(sys.argv[1:])

    print("\nSearching the knowledge base...")

    chunks = retrieve_documents(question, top_k=5)

    if not chunks:
        print("No relevant documents found.")
        return

    print("\nRetrieved chunks:")

    for chunk in chunks:
        print(
            f"- {chunk['source']} | "
            f"{chunk['chunk_id']} | "
            f"similarity: {chunk['score']:.4f}"
        )

    best_score = chunks[0]["score"]

    if best_score < MIN_SIMILARITY:
        print("\nANSWER:")
        print("The answer is not covered in the knowledge base.")
        print("\nCITATIONS: []")
        return

    print("\nGenerating answer...")

    result = generate_answer(question, chunks)

    print("\nANSWER:")
    print(result["answer"])

    print("\nCITATIONS:")

    if result["citations"]:
        for citation in result["citations"]:
            print(
                f"- Source: {citation['source']}\n"
                f"  Chunk ID: {citation['chunk_id']}"
            )
    else:
        print("No supporting citations returned.")


if __name__ == "__main__":
    main()
