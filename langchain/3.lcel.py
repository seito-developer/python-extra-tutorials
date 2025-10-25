import sys
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

# コマンドライン引数から文章を取得（1つ目の引数）
# 例: python main.py "要約したい文章"
input_text = sys.argv[1]

# 1. LLM(モデル)の準備
model = ChatOpenAI(model="gpt-3.5-turbo")

# 2. プロンプトテンプレートの準備
prompt = ChatPromptTemplate.from_template(
    "{product} を作るための画期的なアイデアを3つ教えて"
)

# 3. 出力パーサーの準備 (文字列として出力)
output_parser = StrOutputParser()

# 4. LCELでチェーンを組む
# ここがLCELです！ | (パイプ) で繋ぐだけ！
chain = prompt | model | output_parser

# 5. チェーンを実行する
result = chain.invoke({"product": input_text})

print(result)
