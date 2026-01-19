import os
from dotenv import load_dotenv

from langchain_huggingface import HuggingFaceEndpoint, HuggingFaceEmbeddings, ChatHuggingFace
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.chat_history import BaseChatMessageHistory, InMemoryChatMessageHistory
from langchain_community.vectorstores import FAISS

load_dotenv()
os.environ["HUGGINGFACEHUB_API_TOKEN"] = os.getenv("HUGGINGFACEHUB_API_TOKEN")

texts = [
    "LangChain helps developers build LLM applications.",
    "FAISS is used for vector similarity search.",
    "Chat history must be manually maintained in LangChain 1.1.",
    "Retrievers are used in RAG pipelines.",
    "HuggingFace embeddings create vector representations."
]


embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
db = FAISS.from_texts(texts, embeddings)
retriever = db.as_retriever()

store = {}

def get_session_history(session_id: str) -> BaseChatMessageHistory:
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]


rag_prompt_with_history = ChatPromptTemplate.from_messages([
    ("system", "Use the retrieved context to answer the user."),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{question}\n\nContext:\n{context}")
])

llm = ChatHuggingFace(
    llm=HuggingFaceEndpoint(
        repo_id="HuggingFaceH4/zephyr-7b-beta",
        temperature=0.2,
        max_new_tokens=512
    )
)


chain = rag_prompt_with_history | llm

def get_context_from_retriever(question_dict):
    docs = retriever.invoke(question_dict["question"])
    return "\n".join([d.page_content for d in docs])

def ask(session_id: str, question: str) -> str:
    history = get_session_history(session_id)

    
    context = get_context_from_retriever({"question": question})

    history.add_message(HumanMessage(content=question))
    response = chain.invoke({
        "question": question,
        "context": context,
        "history": history.messages
    })

    
    history.add_message(AIMessage(content=response.content))

    return response.content


print("User: What is FAISS?")
print("AI:", ask("session1", "What is FAISS?"))

print("\nUser: What did I ask earlier?")
print("AI:", ask("session1", "What did I ask earlier?"))

print("\nUser: How does LangChain handle memory?")
print("AI:", ask("session1", "How does LangChain handle memory?"))
