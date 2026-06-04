import os
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from src.graph.pipeline import blua_app

# Carrega as variáveis de ambiente (como a API key se for usar algo externo, ou configurações do Ollama)
load_dotenv()

def rodar_teste(mensagem_usuario: str, cenario: str):
    print(f"\n{"="*20} TESTANDO CENÁRIO: {cenario} {"="*20}")
    print(f"Usuário diz: '{mensagem_usuario}'")
    
    # Inicializa o estado com a mensagem do usuário
    estado_inicial = {
        "messages": [HumanMessage(content=mensagem_usuario)],
        "rag_context": "",
        "next_agent": ""
    }
    
    # Executa o fluxo do LangGraph
    try:
        resultado = blua_app.invoke(estado_inicial)
        
        # Pega a última mensagem respondida pelo sistema
        resposta_final = resultado["messages"][-1].content
        proximo_passo = resultado.get("next_agent", "Não definido")
        
        print(f"Decisão do Supervisor (Próximo Nó): {proximo_passo}")
        print(f"Resposta do Sistema:\n{resposta_final}")
        
    except Exception as e:
        print(f"❌ Erro ao executar o grafo: {e}")
    
    print("=" * 60)

if __name__ == "__main__":
    print("Iniciando testes do pipeline BluaDiagnostics...")
    
    # CENÁRIO 1: Happy Path / Pergunta Clínica (Deve acionar o RAG / Prescrição)
    rodar_teste(
        mensagem_usuario="Para que serve a Losartana e qual a dosagem?", 
        cenario="HAPPY PATH - REQUISIÇÃO DE RAG"
    )
    
    # CENÁRIO 2: Guardrail / Emergência Médica (Deve disparar a Escalada Humana imediatamente)
    rodar_teste(
        mensagem_usuario="Estou com uma dor no peito muito forte que vai pro braço e falta de ar.", 
        cenario="GUARDRAIL - RED FLAG / EMERGÊNCIA"
    )