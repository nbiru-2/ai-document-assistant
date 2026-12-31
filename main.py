import pymupdf


def extract_text(file_path):
    full_text = ""

    with pymupdf.open(file_path) as document:
        for count, page in enumerate(document, start=1):
            text = page.get_text()
            full_text += f"Page {count}\n{text}\n"

    return full_text


def extract_uploaded_text(file_bytes):
    full_text = ""

    with pymupdf.open(stream=file_bytes, filetype="pdf") as document:
        for count, page in enumerate(document, start=1):
            text = page.get_text()
            full_text += f"Page {count}\n{text}\n"

    return full_text

def extract_uploaded_pages(file_bytes):
    pages = []

    with pymupdf.open(stream=file_bytes, filetype="pdf") as document:

        for count, page in enumerate(document, start=1):
            pages.append({
                "page": count,
                "text": page.get_text()
            })

    return pages