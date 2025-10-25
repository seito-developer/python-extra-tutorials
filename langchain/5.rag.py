# rag_basic_lcel.py
import os
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import TextLoader

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough, RunnableLambda

# --- 1. .env 読み込み ---
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# --- 2. ドキュメント読み込み（notes.txt を用意） ---
loader = TextLoader("faq.txt", encoding="utf-8")
docs = loader.load()

# --- 3. ベクトルDB作成 ---
embeddings = OpenAIEmbeddings()
vectorstore = FAISS.from_documents(docs, embeddings)
retriever = vectorstore.as_retriever()

# retriever が返す Document のリストを文字列に整形
format_docs = RunnableLambda(lambda ds: "\n\n".join(d.page_content for d in ds))

# --- 4. モデル & プロンプト ---
llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)

prompt = ChatPromptTemplate.from_template(
    "あなたは親切なアシスタントです。\n"
    "以下の参考情報に基づいて、質問に日本語で簡潔に答えてください。\n\n"
    "質問: {question}\n\n"
    "参考情報:\n{context}\n"
)

# --- 5. LCEL で RAG チェーン ---
rag_chain = (
    {
        "context": retriever | format_docs,     # 検索 → 文字列整形
        "question": RunnablePassthrough()       # ユーザー質問そのまま
    }
    | prompt
    | llm
)

# --- 6. 実行 ---
query = input("質問を入力してください：")
response = rag_chain.invoke(query)

print("\n=== 回答 ===")
print(response.content)
