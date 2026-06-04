from langchain_core.documents import Document
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

docs = [
    Document(
        page_content="Hipertensão é uma condição caracterizada por pressão arterial elevada."
    ),
    Document(
        page_content="Losartana é utilizada para tratamento da hipertensão."
    ),
]

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

db = Chroma.from_documents(
    docs,
    embeddings,
    collection_name="teste_retriever"
)

results = db.similarity_search(
    "Para que serve Losartana?",
    k=1
)

print(results[0].page_content)