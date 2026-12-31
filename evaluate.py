from pathlib import Path
from main import extract_uploaded_pages
from rag import chunk_pages, create_embeddings, ask_with_sources

# Prepare the test document
file_bytes = Path("samples/sample.pdf").read_bytes()

pages = extract_uploaded_pages(file_bytes)
chunks = chunk_pages(pages)

embeddings = create_embeddings(
    [chunk["text"] for chunk in chunks]
)

# Define test cases
test_cases = [
    {
        "question": "How many moons does Mars have?",
        "expected": [
            ["two moons", "2 moons",
             "two small moons", "2 small moons"]
        ]
    },
    {
        "question": "What are Mars's moons called?",
        "expected": [
            ["phobos"],
            ["deimos"]
        ]
    },
    {
        "question": "How far is Mars from the Sun?",
        "expected": [
            ["227.94", "227,940,000", "141.63"]
        ]
    },
    {
        "question": "How far is Mars from Earth?",
        "expected": [
            ["does not contain",
             "not provided",
             "not mentioned",
             "not available",
             "not specified",
             "not stated",
             "insufficient information"]
        ]
    }
]

# Execute evaluation
passed = 0

for count, test in enumerate(test_cases, start=1):

    answer, sources = ask_with_sources(
        test["question"],
        chunks,
        embeddings
    )

    result = all(
        any(keyword in answer.lower() for keyword in group)
        for group in test["expected"]
    )

    if result:
        passed += 1

    print("\n" + "=" * 50)
    print(f"Test {count}")
    print("Question:", test["question"])
    print("Answer:", answer)
    print("Result:", "PASS" if result else "FAIL")

# Display summary
total = len(test_cases)
pass_rate = (passed / total) * 100

print("\n" + "=" * 50)
print("EVALUATION SUMMARY")
print("=" * 50)
print(f"Total tests: {total}")
print(f"Passed: {passed}")
print(f"Failed: {total - passed}")
print(f"Pass rate: {pass_rate:.1f}%")