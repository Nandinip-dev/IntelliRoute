from intelliroute.rag.document_loader import load_document
def split_text(text, chunk_size=500, overlap=100):

    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError(
            "Overlap must be non-negative and smaller than chunk size."
        )

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end]

        if chunk.strip():
            chunks.append(chunk.strip())

        start += chunk_size - overlap

    return chunks


def create_chunks(documents, chunk_size=500, overlap=100):

    all_chunks = []

    for document in documents:

        text = document["text"]

        chunks = split_text(
            text,
            chunk_size,
            overlap
        )

        for chunk in chunks:

            all_chunks.append({
                "text": chunk,
                "page": document["page"]
            })

    return all_chunks


# Test chunking independently
if __name__ == "__main__":

    from intelliroute.rag.document_loader import load_document

    documents = load_document("data/python_notes.txt")

    chunks = create_chunks(
        documents,
        chunk_size=500,
        overlap=100
    )

    print("\n----- TEXT CHUNKING RESULT -----")

    print("Total chunks:", len(chunks))

    for index, chunk in enumerate(chunks, start=1):

        print(f"\nChunk {index}")
        print("Page:", chunk["page"])
        print("Content:")
        print(chunk["text"])

    print("\nText chunking completed successfully!")
