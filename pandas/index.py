import pandas as pd
import matplotlib.pyplot as plt

# サンプルデータの作成
# https://docs.google.com/spreadsheets/d/1WNK1aIiBU8I-GI5ZmTo2PYJMzJlmwS0Kn2rBjucvaOw/edit?gid=0#gid=0
data = {
    'Month': ['2025/1', '2025/2', '2025/3', '2025/4', '2025/5', '2025/6'],
    'Item A': [100, 120, 150, 130, 160, 180],
    'Item B': [80, 90, 85, 110, 130, 120]
}

# データの読み込み
df = pd.DataFrame(data)

# 分析しやすくするために「月」カラムをインデックスに設定します
df = df.set_index('Month')

# 棒グラフ
df.plot(
    kind='line', 
    stacked=True, # これで積み上げになる
    title='Monthly Sale (Item A + B)', 
    xlabel='Month',
    ylabel='Sales(10,000 yen)',
    figsize=(10, 6),
)

# # 棒グラフ
# df.plot(
#     kind='bar', 
#     stacked=True, # これで積み上げになる
#     title='Monthly Sale (Item A + B)', 
#     xlabel='Month',
#     ylabel='Sales(10,000 yen)',
#     figsize=(10, 6),
#     rot=0 # X軸のラベルを回転させない（横向き）
# )

# 円グラフ
df.plot(
    kind='pie', 
    title='Monthly Sale (Item A + B)', 
    xlabel='Month',
    ylabel='Sales(10,000 yen)',
    figsize=(10, 6),
    subplots=True
)

# グラフを表示
plt.show()