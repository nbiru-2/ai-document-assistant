from ollama import embed
import numpy as np
def chunk_text(text, chunk_size=100, overlap=20):
    words = text.split()
    chunks = []

    step = chunk_size - overlap

    for i in range(0, len(words), step):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)

        if i + chunk_size >= len(words):
            break

    return chunks


def create_embeddings(chunks):

    texts = [
        f"search_document: {chunk}"
        for chunk in chunks
    ]

    response = embed(
        model="nomic-embed-text",
        input=texts
    )

    return response.embeddings

def embed_question(question):

    response = embed(
        model="nomic-embed-text",
        input=f"search_query: {question}"
    )

    return response.embeddings[0]

def cosine_similarity(a, b):

    denominator = np.linalg.norm(a) * np.linalg.norm(b)

    if denominator == 0:
        return 0.0

    return np.dot(a, b) / denominator
def retrieve_chunks(question, chunks, embeddings, top_k=3):

    question_vector = embed_question(question)

    scores = []

    for vector in embeddings:
        score = cosine_similarity(question_vector, vector)
        scores.append(score)

    ranked = sorted(
        zip(chunks, scores),
        key=lambda item: item[1],
        reverse=True
    )

    return ranked[:top_k]

def ask_with_rag(question, chunks, embeddings):

    from ai import ask_ai

    results = retrieve_chunks(question, chunks, embeddings)

    context = "\n\n".join(
        chunk for chunk, score in results
    )

    answer = ask_ai(question, context)

    return answer

def chunk_pages(pages):
    chunks = []

    for page in pages:

        for chunk in chunk_text(page["text"]):

            chunks.append({
                "page": page["page"],
                "text": chunk
            })

    return chunks

def ask_with_sources(question, chunks, embeddings):

    from ai import ask_ai

    results = retrieve_chunks(question, chunks, embeddings)

    context = "\n\n".join(
        f"Page {chunk['page']}:\n{chunk['text']}"
        for chunk, score in results
    )

    answer = ask_ai(question, context)

    return answer, results

if __name__ == "__main__":
    from main import extract_text

    document = extract_text("samples/sample.pdf")

    chunks = chunk_text(document)
    embeddings = create_embeddings(chunks)

    question = "How many moons does Mars have?"

    answer = ask_with_rag(question, chunks, embeddings)

    print(answer)