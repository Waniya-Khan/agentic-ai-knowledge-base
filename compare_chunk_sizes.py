
import json
from pathlib import Path

from rag.document_loader import load_documents
from rag.chunker import create_chunks
from rag.embeddings import generate_embeddings
from rag.retriever import cosine_similarity


PROJECT_FOLDER = Path(__file__).resolve().parent
DATA_FOLDER = PROJECT_FOLDER / "data"

# Four answerable questions and their expected source documents.
TEST_QUESTIONS = [
    {
        "question": "What are agentic AI systems?",
        "expected_sources": ["01_agentic_ai_fundamentals.md"]
    },
    {
        "question": "How do AI agents use tools?",
        "expected_sources": ["04_tool_and_function_calling.md"]
    },
    {
        "question": "What are the main components of an AI agent architecture?",
        "expected_sources": ["02_agent_architecture.md"]
    },
    {
        "question": "What is the Model Context Protocol and why is it useful?",
        "expected_sources": ["06_model_context_protocol.md"]
    }
]

# The fifth question is intentionally unsupported.
UNSUPPORTED_QUESTION = "What is the capital city of Mars?"

CONFIGURATIONS = [
    {
        "name": "A: 800 characters, 150 overlap",
        "chunk_size": 800,
        "overlap": 150,
        "index_file": "track_b_800_150.json"
    },
    {
        "name": "B: 400 characters, 75 overlap",
        "chunk_size": 400,
        "overlap": 75,
        "index_file": "track_b_400_75.json"
    }
]


def build_experimental_index(documents, configuration):
    """Build and save an experimental index."""

    chunks = create_chunks(
        documents,
        chunk_size=configuration["chunk_size"],
        overlap=configuration["overlap"]
    )

    texts = [chunk["text"] for chunk in chunks]
    embeddings = generate_embeddings(texts)

    saved_items = []

    for chunk, embedding in zip(chunks, embeddings):
        saved_items.append({
            "chunk_id": chunk["chunk_id"],
            "source": chunk["source"],
            "text": chunk["text"],
            "embedding": embedding
        })

    output_file = DATA_FOLDER / configuration["index_file"]

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(saved_items, file)

    return saved_items


def search_index(question, index, top_k=5):
    """Retrieve the top matching chunks."""

    question_embedding = generate_embeddings([question])[0]

    results = []

    for item in index:
        score = cosine_similarity(
            question_embedding,
            item["embedding"]
        )

        results.append({
            "source": item["source"],
            "chunk_id": item["chunk_id"],
            "score": score
        })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:top_k]


def main():

    DATA_FOLDER.mkdir(exist_ok=True)

    documents = load_documents()

    print(f"Loaded documents: {len(documents)}")

    all_results = []

    for configuration in CONFIGURATIONS:

        print("\n" + "=" * 65)
        print(configuration["name"])
        print("=" * 65)

        index = build_experimental_index(
            documents,
            configuration
        )

        print(f"Chunks created: {len(index)}")
        print(f"Index saved: {configuration['index_file']}")

        hits = 0
        question_results = []

        for test in TEST_QUESTIONS:

            results = search_index(
                test["question"],
                index,
                top_k=5
            )

            hit = any(
                result["source"] in test["expected_sources"]
                for result in results
            )

            if hit:
                hits += 1

            print(f"\nQuestion: {test['question']}")
            print(f"Expected source: {test['expected_sources']}")
            print(f"Expected source in top 5: {'YES' if hit else 'NO'}")

            print("Retrieved sources:")

            for result in results:
                print(
                    f"- {result['source']} "
                    f"({result['score']:.4f})"
                )

            question_results.append({
                "question": test["question"],
                "expected_sources": test["expected_sources"],
                "hit": hit,
                "top_results": results
            })

        hit_rate = (hits / len(TEST_QUESTIONS)) * 100

        unsupported_results = search_index(
            UNSUPPORTED_QUESTION,
            index,
            top_k=5
        )

        unsupported_best_score = unsupported_results[0]["score"]

        print("\nUnsupported question:")
        print(UNSUPPORTED_QUESTION)
        print(f"Best similarity: {unsupported_best_score:.4f}")
        print(
            "Expected refusal: "
            + (
                "YES"
                if unsupported_best_score < 0.50
                else "NEEDS REVIEW"
            )
        )

        print(f"\nRetrieval hits: {hits}/{len(TEST_QUESTIONS)}")
        print(f"Retrieval hit rate: {hit_rate:.1f}%")

        all_results.append({
            "configuration": configuration["name"],
            "chunk_size": configuration["chunk_size"],
            "overlap": configuration["overlap"],
            "total_chunks": len(index),
            "hits": hits,
            "total_answerable_questions": len(TEST_QUESTIONS),
            "hit_rate_percent": hit_rate,
            "unsupported_best_score": unsupported_best_score,
            "unsupported_refusal_expected": unsupported_best_score < 0.50,
            "questions": question_results
        })

    results_file = DATA_FOLDER / "track_b_results.json"

    with open(results_file, "w", encoding="utf-8") as file:
        json.dump(all_results, file, indent=4)

    print("\n" + "=" * 65)
    print("TRACK B COMPARISON SUMMARY")
    print("=" * 65)

    for result in all_results:
        print(
            f"{result['configuration']}: "
            f"{result['hits']}/4 hits "
            f"({result['hit_rate_percent']:.1f}%)"
        )

    print(f"\nFull results saved to: {results_file}")


if __name__ == "__main__":
    main()
