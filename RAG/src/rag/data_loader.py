from pathlib import Path
from typing import List

from langchain_community.document_loaders import (
    CSVLoader,
    Docx2txtLoader,
    PyPDFLoader,
    TextLoader,
)
from langchain_core.documents import Document

LOADERS = {
    ".pdf": PyPDFLoader,
    ".txt": TextLoader,
    ".csv": CSVLoader,
    ".docx": Docx2txtLoader,
}


def load_all_documents(data_dir: str) -> List[Document]:
    """Load all supported files in data_dir and its subfolders."""
    data_path = Path(data_dir).resolve()
    if not data_path.is_dir():
        raise FileNotFoundError(f"Data folder not found: {data_path}")

    documents = []
    for file in sorted(data_path.rglob("*")):
        loader_class = LOADERS.get(file.suffix.lower())
        if loader_class is None:
            continue
        try:
            docs = loader_class(str(file)).load()
            documents.extend(docs)
            print(f"Loaded {len(docs)} documents from {file.name}")
        except Exception as error:
            print(f"Failed to load {file.name}: {error}")

    return documents       


    ## Text files
    ## Add support for loading text files
    text_files = list(data_path.glob("**/*.txt"))
    print(f"Found {len(text_files)} text files.")
    for text_file in text_files:
        print(f"Loading text file: {text_file}")
        try:
            loader = TextLoader(str(text_file))
            loaded_docs = loader.load()
            print(f"Loaded {len(loaded_docs)} documents from {text_file}.")
            documents.extend(loaded_docs)
        except Exception as e:
            print(f"Error loading text file {text_file}: {e}")


            ### DOCX files
    docx_files = list(data_path.glob("**/*.docx"))
    print(f"Found {len(docx_files)} DOCX files.")
    for docx_file in docx_files:
        print(f"Loading DOCX file: {docx_file}")
        try:
            loader = Docx2txtLoader(str(docx_file))
            loaded_docs = loader.load()
            print(f"Loaded {len(loaded_docs)} documents from {docx_file}.")
            documents.extend(loaded_docs)
        except Exception as e:
            print(f"Error loading DOCX file {docx_file}: {e}")


            ### JSON files
    json_files = list(data_path.glob("**/*.json"))
    print(f"Found {len(json_files)} JSON files.")
    for json_file in json_files:
        print(f"Loading JSON file: {json_file}")
        try:
            loader = JSONLoader(str(json_file))
            loaded_docs = loader.load()
            print(f"Loaded {len(loaded_docs)} documents from {json_file}.")
            documents.extend(loaded_docs)
        except Exception as e:
            print(f"Error loading JSON file {json_file}: {e}")       


    ### CSV files
    csv_files = list(data_path.glob("**/*.csv"))
    print(f"Found {len(csv_files)} CSV files.")
    for csv_file in csv_files:
        print(f"Loading CSV file: {csv_file}")
        try:
            loader = CSVLoader(str(csv_file))
            loaded_docs = loader.load()
            print(f"Loaded {len(loaded_docs)} documents from {csv_file}.")
            documents.extend(loaded_docs)
        except Exception as e:
            print(f"Error loading CSV file {csv_file}: {e}")


       #sql files
    sql_files = list(data_path.glob("**/*.sql"))
    print(f"Found {len(sql_files)} SQL files.")
    for sql_file in sql_files:
        print(f"Loading SQL file: {sql_file}")
        try:
            loader = TextLoader(str(sql_file))
            loaded_docs = loader.load()
            print(f"Loaded {len(loaded_docs)} documents from {sql_file}.")
            documents.extend(loaded_docs)
        except Exception as e:
            print(f"Error loading SQL file {sql_file}: {e}")             


      # excel files
    excel_files = list(data_path.glob("**/*.xlsx"))
    print(f"Found {len(excel_files)} Excel files.")
    for excel_file in excel_files:
        print(f"Loading Excel file: {excel_file}")
        try:
            loader = UnstructuredExcelLoader(str(excel_file))
            loaded_docs = loader.load()
            print(f"Loaded {len(loaded_docs)} documents from {excel_file}.")
            documents.extend(loaded_docs)
        except Exception as e:
            print(f"Error loading Excel file {excel_file}: {e}")      