import PyPDF2

def read_file(path):
    if path.endswith(".txt") or path.endswith(".csv"):
        with open(path, "r", encoding="utf-8") as f:
            return f.read()

    if path.endswith(".pdf"):
        reader = PyPDF2.PdfReader(path)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
        return text

def write_file(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
