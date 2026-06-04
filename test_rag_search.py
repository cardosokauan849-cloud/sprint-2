from src.rag.retriever import retriever

docs = retriever.invoke(
    "Para que serve Losartana?"
)

for doc in docs:
    print(doc.page_content)