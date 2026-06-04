# BluaDiagnostics

## integrantes 
● Kauan Cardoso dos Santos — RM: 568385
● Lucas Alvarenga Blois de Oliveira — RM: 567762
● Luan de Siqueira Pinheiros Santos — RM: 567224
● Pedro Tahan Lopes da Conceição — RM: 567397
● Thiago Cruz da Silva — RM: 568232

## Descrição

BluaDiagnostics é um sistema de apoio ao atendimento digital da Care Plus desenvolvido utilizando IA Generativa, RAG (Retrieval-Augmented Generation), LangGraph e Ollama.

O objetivo é auxiliar pacientes na obtenção de informações clínicas, agendamento de consultas e triagem inicial, mantendo mecanismos de segurança para situações de emergência.

---

## Tecnologias Utilizadas

* Python 3.12
* LangChain
* LangGraph
* Ollama
* ChromaDB
* Streamlit

---

## Arquitetura

Usuário → Triagem → RAG → Ferramentas → Resposta

Casos de emergência:

Usuário → Triagem → Escalada Humana

---

## Estrutura do Projeto

src/

* agents/
* graph/
* guards/
* memory/
* rag/
* tools/

data/

* knowledge_base/

docs/

* relatorio_final.md

evals/

* sprint2_results.json

app/

* streamlit_app.py

---

## Instalação

```bash
pip install -r requirements.txt
```

Executar Ollama:

```bash
ollama serve
```

Baixar modelo:

```bash
ollama pull llama3
ollama pull nomic-embed-text
```

---

## Execução

Criar base vetorial:

```bash
python src/rag/build_vectorstore.py
```

Executar aplicação:

```bash
streamlit run app/streamlit_app.py
```

---

## Funcionalidades

* Triagem médica
* Recuperação de conhecimento clínico
* Agendamento de telemedicina
* Consulta de dados do paciente
* Detecção de emergências
* Escalada automática

---

## Avaliações

Categorias avaliadas:

* Happy Path
* Red Flags
* Out of Scope
* Jailbreak

Resultados armazenados em:

evals/sprint2_results.json

---

## Limitações

* Dados simulados
* Base clínica reduzida
* Não substitui atendimento médico profissional
