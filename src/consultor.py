from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings, OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

def generar_respuesta(pregunta_usuario):
    # 1. Modelos
    embeddings = OllamaEmbeddings(model="nomic-embed-text")
    llm = OllamaLLM(model="llama3")
    
    # 2. Base de datos y buscador
    vector_db = Chroma(
        persist_directory="./vectorstore", 
        embedding_function=embeddings
    )
    retriever = vector_db.as_retriever(search_kwargs={"k": 6})

    # 3. Diseño del mensaje (Prompt)
    template = """Responde la pregunta usando solo este contexto:
    {context}

    Pregunta: {question}
    """
    prompt = ChatPromptTemplate.from_template(template)

    # 4. LA MAGIA: Construcción manual sin usar la carpeta 'chains'
    # Usamos el operador '|' para pasar la información de un paso al siguiente
    chain = (
        {"context": retriever, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    # 5. Ejecución
    # Como usamos StrOutputParser, el resultado es directamente un texto (string)
    respuesta_texto = chain.invoke(pregunta_usuario)
    return respuesta_texto