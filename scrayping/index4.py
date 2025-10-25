import requests
from bs4 import BeautifulSoup
import pandas as pd
import time 

# ターゲットにするURL
base_url = "https://blog.bug-fix.org/?page={}"

# 抽出した記事タイトルを格納するための、空のリストを用意する
article_titles = []

page_num = 1

# 1ページ目から5ページ目までをループする
while True:
    # {}の部分に、ページ番号を挿入して、そのページのURLを組み立てる
    url = base_url.format(page_num)
    
    print(f"現在、{page_num}ページ目をスクレイピング中...") # 進捗がわかるように表示
    
    # requestsを使って、ウェブサイトの情報を取得する
    response = requests.get(url)
    response.encoding = response.apparent_encoding
    
    soup = BeautifulSoup(response.text, "html.parser")
    
    articles = soup.find_all("a", class_ = "group")
    
    # 記事が見つからなければ終了
    if not articles:
        print("これ以上のページは存在しません。スクレイピングを終了します。")
        break
    
    for article in articles:
        # タイトルが書かれている見出しタグを探す
        title_tag = article.find("div", {"data-slot": "card-title"})
        
        if title_tag and "Python" in title_tag.get_text():
            
            # 見出しタグからテキスト部分だけを抽出して、余分な空白を削除する
            title = title_tag.get_text(strip=True)
            
            # 最後に、用意しておいたリストにタイトルを追加する
            article_titles.append(title)
    
    # サーバーに負荷をかけないための、思いやりの時間
    # * 連続でスクレイピングをしたら、対象のサーバーに負荷がかかります
    time.sleep(1) # 1秒待つ
    
    # 次のページへ
    page_num += 1

print("スクレイピング完了")

df = pd.DataFrame(article_titles, columns=["記事タイトル"])
df.to_csv("articles.csv", index=False, encoding="utf-8-sig")

print("記事タイトルCSV出力完了")
