import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 0〜20のランダムな勉強時間 100人分
study_hours = np.random.uniform(0, 20, 100) 

# 勉強時間*3 + （平均=30, 標準偏差=10, # 出力配列のサイズ=100）
# 標準偏差とは、データのばらつき（散らばり具合）を表す指標です。データの平均値からの散らばりの大きさを、元のデータと同じ単位で表したものです。標準偏差が大きいほどデータのばらつきが大きく、小さいほどばらつきが小さいことを意味します。
scores = study_hours * 3 + np.random.normal(loc = 30, scale = 10, size = 100) 

# 点数が100を超えたり0未満になったりしないように調整
scores = np.clip(scores, 0, 100) 

df_study = pd.DataFrame({
    'Study Time': study_hours,
    'Test Score': scores
})

# print(df_study.head())

plt.show()

df_study.plot(
    kind='scatter',
    x='Study Time',
    y='Test Score',
    title='Relations with Study Time and Test Score',
    figsize=(10, 6)
)
plt.show()
