import requests
from bs4 import BeautifulSoup
import time
import pandas as pd

base_url = "https://blog.bug-fix.org/?page={}"

article_titles = []

page_num = 1

while True:
    url = base_url.format(page_num)
    
    print(f"現在、{page_num}ページ目をスクレイピング中...")
    
    response = requests.get(url)
    response.encoding = response.apparent_encoding
    
    soup = BeautifulSoup(response.text, "html.parser")
    
    articles = soup.find_all("a", class_ = "group")
    
    if not articles:
        print("これ以上のページは存在しません。スクレイピングを終了します。")
        break
    
    for article in articles:
        
        try:
            title_tag = article.find("div", { "data-slot": "card-title" })
            
            if title_tag and "Python" in title_tag.get_text():
                title = title_tag.get_text(strip=True)
                article_titles.append(title)
        except AttributeError:
            print("タグが見つからないのでスキップします。")
            continue
    
    time.sleep(1)
    
    page_num += 1

print("スクレイピング完了")

df = pd.DataFrame(article_titles, columns=["記事タイトル"])
df.to_csv("articles.csv", index=False, encoding="utf-8-sig")

print("記事タイトルCSV出力完了")