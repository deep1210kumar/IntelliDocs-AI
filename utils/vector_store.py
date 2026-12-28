
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


# Persistent database location
DB_PATH = "database/chroma_db"


# Initialize embedding model
def get_embeddings():

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return embeddings


# Initialize ChromaDB
def get_vector_store():

    embeddings = get_embeddings()

    vector_store = Chroma(
        collection_name="document_collection",
        embedding_function=embeddings,
        persist_directory=DB_PATH
    )

    return vector_store


# Convert extracted content into chunks
def create_chunks(documents):

    text_documents = []

    for item in documents:

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )

        chunks = splitter.split_text(item["content"])

        for chunk in chunks:

            text_documents.append(
                Document(
                    page_content=chunk,
                    metadata=item["metadata"]
                )
            )

    return text_documents


# Add documents to ChromaDB
def add_documents(documents):

    if not documents:
        return

    vector_store = get_vector_store()

    chunks = create_chunks(documents)

    if chunks:
        vector_store.add_documents(chunks)


# Search relevant information
def retrieve_context(question, session_id, k=4):

    vector_store = get_vector_store()

    results = vector_store.similarity_search(
        question,
        k=k,
        filter={"session_id": session_id}
    )

    return results
