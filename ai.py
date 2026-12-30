from ollama import chat
from main import extract_text

def ask_ai(question, document_text):

    prompt = f"""
    Answer using the provided document.
    If the answer is not in the document, say so.

    Document: {document_text}

    Question: {question}
    """

    response = chat(
        model="qwen2.5:1.5b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.message.content

document = extract_text("samples/sample.pdf")

while True:
    question = input("Ask a question (q to quit): ")
    if question== "" or question == " ":
        print("Did you want to say sth? Enter a text")
        continue

    if question.lower().strip() == "q":
        print("Goodbye!")
        break
    answer = ask_ai(question, document)
    print(f"\nAI: {answer}\n")