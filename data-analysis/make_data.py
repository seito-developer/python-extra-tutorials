# 教材「データ分析入門」の架空データ（受講生50人）を作るスクリプト。
# 受講生には生成済みの study_data.csv を配る。seedを固定しているので、何度実行しても同じCSVになる。
import numpy as np
import pandas as pd

SEED = 251
N = 25  # 1クラスの人数

rng = np.random.default_rng(SEED)
hours = np.round(rng.lognormal(mean=1.7, sigma=0.55, size=2 * N) * 2) / 2  # 0.5時間刻み
hours = np.clip(hours, 1, 40)
base = 42 + 3.2 * np.minimum(hours, 12)  # 12時間を超えると点数の伸びが頭打ちになる
noise = np.concatenate([rng.normal(0, 5, N), rng.normal(0, 15, N)])  # A組は散らばり小、B組は大
score = np.clip(np.round(base + noise), 0, 100).astype(int)

df = pd.DataFrame({
    "student_id": range(1, 2 * N + 1),
    "class": ["A"] * N + ["B"] * N,
    "study_hours": hours,
    "score": score,
})
df.to_csv("study_data.csv", index=False)
