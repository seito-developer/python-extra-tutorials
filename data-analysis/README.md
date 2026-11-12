# 各種サンプルコードの説明
- [data_analysis_intro.ipynb](data_analysis_intro.ipynb) 「データ分析入門」の動画内で解説しているノートブック（平均・中央値・ヒストグラム・標準偏差・信頼区間・相関分析）
- [study_data.csv](study_data.csv) 動画で使う架空の受講生50人のデータ（実在の受講生のデータではありません）
- [make_data.py](make_data.py) study_data.csv を作ったスクリプト（乱数のseedを固定しているので、何度実行しても同じCSVになります）

## 準備
```bash
uv venv -p 3.12
uv pip install pandas matplotlib scipy ipykernel
```
VS CodeにJupyter拡張を入れ、ノートブックのカーネルにこのフォルダの `.venv` を選んでください。
