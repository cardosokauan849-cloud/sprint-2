from src.agents.rag_agent import rag_agent

state = {
    "question": "Para que serve Losartana?"
}

result = rag_agent(state)

print(result["rag_context"])