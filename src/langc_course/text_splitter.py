
from langchain_text_splitters import (
    CharacterTextSplitter,
    Language,
    MarkdownHeaderTextSplitter,
    RecursiveCharacterTextSplitter,
    TextSplitter,
    TokenTextSplitter,
)

from langchain_core.documents import Document
from dotenv import load_dotenv

load_dotenv()


SAMPLE_TEXT = """
This is a sample text that will be used to demonstrate the functionality of the text splitter. The text splitter will break it into smaller chunks based on the specified chunk size and overlap. This is useful for processing large documents or texts that need to be divided into manageable pieces for further analysis or processing. The text splitter can be configured to split the text in various ways, such as by characters, tokens, sentences, or even based on specific headers in markdown documents. This allows for flexibility in how the text is divided and can be tailored to the specific needs of the application or analysis being performed.
"""


SAMPLE_CODE = """
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)


def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
"""


def recursive_splitter():
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
        separators=["\n\n", "\n", " ", ""],
    )

    chunks = splitter.split_text(SAMPLE_TEXT)

    print(f"Recursive Splitter created {len(chunks)} chunks:")
    print(f"Original length: {len(SAMPLE_TEXT)} characters")
    print(f"Total length of chunks: {sum(len(chunk) for chunk in chunks)} characters")

    if chunks:
        average_length = sum(len(chunk) for chunk in chunks) / len(chunks)
        print(f"Average chunk length: {average_length:.2f} characters")

    for i, chunk in enumerate(chunks):
        print(f"\nChunk {i + 1}:")
        print(chunk)

if __name__ == "__main__":
    print("Demonstrating Recursive Character Text Splitter:")
    recursive_splitter()



def overlap_importance():
    text = "This is a sample text that will be used to demonstrate the functionality of the text splitter." * 10  # Repeat the text to make it longer

    no_overlap = RecursiveCharacterTextSplitter(
        chunk_size=50,
        chunk_overlap=0,
        separators=["\n\n", "\n", " ", ""], 
    )
    chunks_no_overlap = no_overlap.split_text(text)

    with_overlap = RecursiveCharacterTextSplitter(
        chunk_size=50,
        chunk_overlap=20,
        separators=["\n\n", "\n", " ", ""], 
    )
    chunks_with_overlap = with_overlap.split_text(text)

    print("Chunks without overlap:")
    for i, chunk in enumerate(chunks_no_overlap):
        print(f"Chunk {i + 1}: {chunk}")

    print("\nChunks with overlap:")
    for i, chunk in enumerate(chunks_with_overlap):
        print(f"Chunk {i + 1}: {chunk}")


if __name__ == "__main__":
    print("Demonstrating the importance of overlap in text splitting:")
    overlap_importance()        