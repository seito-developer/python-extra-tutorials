import sys
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

# コマンドライン引数から文章を取得（1つ目の引数）
# 例: python main.py "要約したい文章"
input_text = sys.argv[1]

# model="gpt-4" や "gpt-3.5-turbo" などを指定
# temperature は「創造性」の度合い。0に近いほど正確、1に近いほどランダムで創造的に。
model = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7)

# 実行は .invoke() メソッド
response = model.invoke(f"{input_text}について、高校生にもわかるように短く説明して")

print(response) 
# -> AIMessage(content='LangChain（ラングチェーン）っていうのはね、...', response_metadata=...)

# 回答の「中身」だけが欲しい場合は .content
print(response.content)
# -> LangChain（ラングチェーン）っていうのはね、...
