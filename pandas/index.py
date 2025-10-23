import pandas as pd
import matplotlib.pyplot as plt

from data import data

# データの読み込み
df = pd.DataFrame(data)

# 分析しやすくするために「月」カラムをインデックスに設定します
df = df.set_index('Month')

# DataFrame全体を折れ線グラフにする(df.plot(kind='line') でもOK)
# df.plot() 

# 商品Aの売上だけを折れ線グラフにする
# df['商品A売上'].plot()

# df.plot(
#     title='Monthly Sales', 
#     xlabel='Month', 
#     ylabel='Sales(10,000 yen)', 
#     figsize=(10, 6), # 横10インチ, 縦6インチ
#     grid=True
# )

# 棒グラフ
df.plot(kind='bar')

df.plot(
    kind='bar', 
    stacked=True, # これで積み上げになる
    title='Monthly Sale (Item A + B)', 
    xlabel='Month',
    ylabel='Sales(10,000 yen)',
    figsize=(10, 6),
    rot=0 # X軸のラベルを回転させない（横向き）
)

# グラフを表示
plt.show()