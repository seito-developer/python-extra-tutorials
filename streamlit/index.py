import streamlit as st

# ## 1. テキスト表示系
# 文章やコードを表示するための機能です。

# * `st.title("テキスト")`: **一番大きな見出し** (h1相当)
st.title("テキスト")
# * `st.header("テキスト")`: **中くらいの見出し** (h2相当)
st.header("テキスト")
# * `st.subheader("テキスト")`: **小さな見出し** (h3相当)
st.subheader("テキスト")
# * `st.write("テキスト")`: **万能な表示**（Markdown記法やPythonの変数なども自動で解釈します）
st.write("テキスト")
# * `st.markdown("Markdownテキスト")`: **Markdown専用**の表示
st.markdown(
    """ 
    ---ここからマークダウン---
    # Headline 1
    ## Headline 2
    ### Headline 3
    
    - list 1
    - list 2
    - list 3

    **There's :rainbow[so much] you can build!**
    
    We prepared a few examples for you to get started. Just 
    click on the buttons above and discover what you can do 
    with Streamlit. 
    """
)
# * `st.code("コード", language="python")`: **プログラムコード**を色付きで表示
st.code("コード", language="python")
# * `st.text("テキスト")`: **整形済みテキスト**（改行やスペースをそのまま表示）
st.text("テキスト")
# * `st.latex("r'\int_a^b f(x) dx'")`: **数式** (LaTeX形式) を表示
st.latex("r'\int_a^b f(x) dx'")

# ---

# ## 2. メディア表示系
# 画像や動画を表示するための機能です。

# * `st.image("画像URL" or "ファイルパス")`: **画像**を表示
st.image("https://placehold.jp/150x150.png")
# * `st.video("動画URL" or "ファイルパス")`: **動画** (YouTubeなども可) を表示
st.video("https://youtu.be/sd21Igx4HtA?si=3mQwIZ7NNRw7Mjo9")
# * `st.audio("音声URL" or "ファイルパス")`: **音声** (MP3など) を表示
st.audio("https://samplelib.com/lib/preview/mp3/sample-3s.mp3")

# ---

# ## 3. インタラクティブ系（ウィジェット）
# ユーザーが操作できる部品です。

# * `st.button("ラベル")`: **ボタン**
st.button("ラベル")
# * `st.checkbox("ラベル")`: **チェックボックス**
st.checkbox("ラベル")
# * `st.radio("ラベル", ["選択肢1", "選択肢2"])`: **ラジオボタン** (1つだけ選択)
st.radio("ラベル", ["選択肢1", "選択肢2"])
# * `st.selectbox("ラベル", ["選択肢1", "選択肢2"])`: **ドロップダウン選択** (1つだけ選択)
st.selectbox("ラベル", ["選択肢1", "選択肢2"])
# * `st.multiselect("ラベル", ["選択肢1", "選択肢2"])`: **複数選択ボックス**
st.multiselect("ラベル", ["選択肢1", "選択肢2"])
# * `st.slider("ラベル")`: **スライダー** (数値を選ぶ)
st.slider("ラベル")
# * `st.select_slider("ラベル", ["S", "M", "L"])`: **スライダー** (リストから選ぶ)
st.select_slider("ラベル", ["S", "M", "L"])
# * `st.text_input("ラベル", placeholder="入力例")`: **1行のテキスト入力欄**
st.text_input("ラベル", placeholder="入力例")
# * `st.text_area("ラベル")`: **複数行のテキスト入力欄**
st.text_area("ラベル")
# * `st.number_input("ラベル")`: **数値入力欄**
st.number_input("ラベル")
# * `st.date_input("ラベル")`: **日付入力** (カレンダー)
st.date_input("ラベル")
# * `st.time_input("ラベル")`: **時間入力**
st.time_input("ラベル")
# * `st.file_uploader("ラベル")`: **ファイルアップロード**
st.file_uploader("ラベル")
# * `st.download_button("ラベル", data="ダウンロード内容")`: **ダウンロードボタン**
st.download_button("ラベル", data="ダウンロード内容")
# * `st.color_picker("ラベル")`: **カラーピッカー**
st.color_picker("ラベル")

# ---

# ## 4. レイアウト系
# ページの配置を整えるための機能です。

# * `st.sidebar`: `st.sidebar.title("...")` のように、他のコマンドの前に付けると**サイドバー**に表示されます。
# st.sidebar
# * `st.columns(2)`: ページを**縦に分割（カラム）**します。( `with` 構文と一緒に使います)
st.columns(2)
# * `st.tabs(["タブ1", "タブ2"])`: **タブ切り替え**を作成します。( `with` 構文と一緒に使います)
st.tabs(["タブ1", "タブ2"])
# * `st.expander("クリックで開くタイトル")`: **折りたたみ可能な領域**を作成します。( `with` 構文と一緒に使います)
st.expander("クリックで開くタイトル")
# * `st.container()`: 要素をまとめるための**空の箱**（コンテナ）を作成します。
st.container()

# ---

# ## 5. ステータス・通知系
# メッセージやアニメーションを表示するための機能です。

# * `st.success("成功メッセージ")`: **成功** (緑色) の通知
st.success("成功メッセージ")
# * `st.info("情報メッセージ")`: **情報** (青色) の通知
st.info("情報メッセージ")
# * `st.warning("警告メッセージ")`: **警告** (黄色) の通知
st.warning("警告メッセージ")
# * `st.error("エラーメッセージ")`: **エラー** (赤色) の通知
st.error("エラーメッセージ")
# * `st.spinner("処理中...")`: **処理中であること**を示すスピナー (くるくる回るアイコン)
st.spinner("処理中...")
# * `st.progress(0)`: **プログレスバー** (進捗状況)
st.progress(0)
# * `st.balloons()`: **風船**を飛ばすアニメーション
st.balloons()
# * `st.snow()`: **雪**を降らせるアニメーション
st.snow()