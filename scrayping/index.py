import requests
from bs4 import BeautifulSoup
import pandas as pd
import time 

# ターゲットにするURL
base_url = 'https://blog.bug-fix.org/?page=1'

# requestsを使って、ウェブサイトの情報を取得する
response = requests.get(base_url)

# 文字化けを防ぐために、エンコーディングを設定する
response.encoding = response.apparent_encoding

# BeautifulSoupを使って、HTMLを解析する
# response.textでHTMLの中身を取り出し、'html.parser'で解析する
soup = BeautifulSoup(response.text, 'html.parser')

# サイト上のすべてのarticleタグを取得する
articles = soup.find_all('a', class_ = "group")

# 抽出した記事タイトルを格納するための、空のリストを用意する
career_articles_titles = []

# 取得したarticleタグのリストを、1つずつループで処理する
for article in articles:
    # まず、記事の中からカテゴリー名が書かれている場所を探す
    category_label = article.find('span', {'data-slot': 'badge'})
    
    # カテゴリーが見つかって、かつそのテキストに「Programming」という文字が含まれていたら
    if category_label and 'Programming' in category_label.get_text():
        # タイトルが書かれている見出しタグを探す
        title_tag = article.find('div', {'data-slot': 'card-title'})
        # 見出しタグからテキスト部分だけを抽出して、余分な空白を削除する
        title = title_tag.get_text(strip=True)
        # 最後に、用意しておいたリストにタイトルを追加する
        career_articles_titles.append(title)

# ループが終わった後で、リストの中身をプリントして確認してみましょう
print(career_articles_titles)