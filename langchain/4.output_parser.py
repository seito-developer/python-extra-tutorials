import sys
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser

# .envの読み込み
load_dotenv()
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

# コマンドライン引数から文章を取得
# 例: python main.py "スマートウォッチ"
input_text = sys.argv[1]

# 1. LLM（モデル）の準備
model = ChatOpenAI(model="gpt-3.5-turbo")

# 2. プロンプトテンプレートの準備
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "あなたはプロのWebライターです。簡潔かつ魅力的な文章を作成します。"),
    ("human", """
        {product} について、キャッチコピーを３案考えてください。
        出力は次のJSON形式で出してください：
        {{
            "product": "{product}",
            "ideas": [
                {{ "title": "アイデア1のタイトル", "description": "概要" }},
                {{ "title": "アイデア2のタイトル", "description": "概要" }},
                {{ "title": "アイデア3のタイトル", "description": "概要" }}
            ]
        }}
    """)
])

# 3. 出力パーサーの準備（JSON形式で受け取る）
output_parser = JsonOutputParser()

# 4. LCELでチェーンを組む（| でつなぐ）
chain = prompt_template | model | output_parser

# 5. 実行
result = chain.invoke({"product": input_text})

# 6. 結果をJSONとして利用
print(result)