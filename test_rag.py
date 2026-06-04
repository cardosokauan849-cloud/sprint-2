from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

print("Chunking OK")

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

print("Embeddings OK")

db = Chroma(
    collection_name="teste",
    embedding_function=embeddings
)

print("Vector Store OK")
