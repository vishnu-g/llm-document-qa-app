from langchain_openai import ChatOpenAI
from langchain.chains import RetrievalQA
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from app.config import settings

embedding_model = HuggingFaceEmbeddings(
    model_name=settings.EMBEDDING_MODEL
)

vector_store = Chroma(
    persist_directory=settings.CHROMA_DB_DIR,
    embedding_function=embedding_model
)

retriever = vector_store.as_retriever(search_kwargs={"k": 4})

llm = ChatOpenAI(
    api_key=settings.OPENAI_API_KEY,
    model=settings.MODEL_NAME,
    temperature=0
)

qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=retriever,
    return_source_documents=True
)

def ask_question(question: str):
    result = qa_chain.invoke({"query": question})

    return {
        "answer": result["result"],
        "sources": [
            {
                "content": doc.page_content[:300]
            }
            for doc in result["source_documents"]
        ]
    }