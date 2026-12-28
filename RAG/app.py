from src.data_loader import load_all_documents


### example usage

if __name__ == "__main__":
    data_path = "data"  # Replace with your actual data directory path
    documents = load_all_documents(data_path)
    print(f"Total documents loaded: {len(documents)}")