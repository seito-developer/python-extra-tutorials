import sys
import os
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

# コマンドライン引数から文章を取得（1つ目の引数）
# 例: python main.py "要約したい文章"
input_text = sys.argv[1]

# .invoke() で変数を渡すと、プロンプトが完成する
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "あなたはプロのWebライターです。簡潔かつ魅力的な文章を作成します。"),
    ("human", "{user_question} について、キャッチコピーを３案考えてください。")
])

model = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7)

# テンプレートを埋める
prompt = prompt_template.invoke({"user_question": input_text})

# modelに直接渡す
response = model.invoke(prompt)

print(response.content)