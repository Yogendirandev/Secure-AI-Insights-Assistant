import os

from langchain.text_splitter import RecursiveCharacterTextSplitter

from langchain_community.document_loaders import PyPDFLoader

from langchain_community.vectorstores import Chroma

from langchain_community.embeddings import HuggingFaceEmbeddings

from config import DATA_PATH, VECTOR_PATH

embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

def create_vector_db():

    documents = []

    for file in os.listdir(DATA_PATH):

        if file.endswith(".pdf"):

            loader = PyPDFLoader(
                os.path.join(DATA_PATH, file)
            )

            docs = loader.load()

            documents.extend(docs)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(documents)

    Chroma.from_documents(
        chunks,
        embedding,
        persist_directory=VECTOR_PATH
    )

    print("Vector DB Created")

def search_pdf(query):

    db = Chroma(
        persist_directory=VECTOR_PATH,
        embedding_function=embedding
    )

    docs = db.similarity_search(query, k=3)

    return docs