from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import CharacterTextSplitter

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from app.core.llm import llm, embeddings


class RagService:
    """
    RAG (Retrieval-Augmented Generation) service using
    LangChain LCEL (recommended approach in 2025).
    """

    def __init__(self):
        # 1. Load documents from a text file
        loader = TextLoader(
            "app/data/knowledge.txt",
            encoding="utf-8"
        )
        documents = loader.load()

        # 2. Split documents into smaller chunks
        splitter = CharacterTextSplitter(
            chunk_size=300,
            chunk_overlap=50
        )
        chunks = splitter.split_documents(documents)

        # 3. Create vector store (FAISS) from document chunks
        vectorstore = FAISS.from_documents(
            chunks,
            embeddings
        )

        # 4. Create retriever from vector store
        retriever = vectorstore.as_retriever()

        # 5. Define prompt template
        prompt = ChatPromptTemplate.from_template(
            """
You must answer the question ONLY using the context below.
If the answer is not in the context, say: "I don't know."

Context:
{context}

Question:
{question}
"""
        )

        # 6. Build LCEL chain
        self.chain = (
            {
                "context": retriever,
                "question": RunnablePassthrough()
            }
            | prompt
            | llm
            | StrOutputParser()
        )

    def ask(self, question: str) -> str:
        """
        Ask a question and get an answer generated
        using retrieved context + LLM.
        """
        return self.chain.invoke(question)