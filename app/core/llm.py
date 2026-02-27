from langchain_openai import ChatOpenAI, OpenAIEmbeddings

llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    temperature=0
)

embeddings = OpenAIEmbeddings()