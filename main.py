import pymupdf
def extract_text(file_path):
    full_text = ""

    with pymupdf.open(file_path) as document:
        for count, page in enumerate(document, start=1):
            text = page.get_text()
            full_text += f"Page {count}\n{text}\n"

    return full_text

#print(extract_text("samples/sample.pdf"))