
import os
import tempfile
from pathlib import Path

from langchain_community.document_loaders import TextLoader, PyPDFLoader
from dotenv import load_dotenv

load_dotenv()


# 1. Load a text file
def load_txt_file(file_path: str):
    temp_file_path = None

    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".txt") as temp_file:
            temp_file.write(Path(file_path).read_bytes())
            temp_file_path = temp_file.name

        loader = TextLoader(temp_file_path, encoding="utf-8")
        documents = loader.load()

        for doc in documents:
            print(doc.page_content)

        return documents

    finally:
        if temp_file_path and os.path.exists(temp_file_path):
            os.remove(temp_file_path)


# 2. Load a PDF file
def pdf_loader(pdf_path: str):
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    print(f"\nLoaded {len(documents)} pages from PDF: {pdf_path}\n")

    for i, doc in enumerate(documents, start=1):
        print(f"\n{'=' * 30} PAGE {i} {'=' * 30}\n")
        print(doc.page_content)

    return documents


# Run the PDF loader
if __name__ == "__main__":
    pdf_path = "/home/yonas/Langc-Course/src/docs/Yonas_Esubalew__CV .pdf"

    documents = pdf_loader(pdf_path)

    print(f"\nTotal pages: {len(documents)}")
