import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

# .envを読み込む
load_dotenv()

# OpenAI接続
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

# タイトル
st.title("📧 Mail Assistant")
st.caption("メールの要約・返信文案・ToDoを自動生成します")

# 入力欄
email_text = st.text_area("メール本文を入力してください", height=200)
# ボタン
if st.button("実行"):

    # 未入力チェック
    if email_text == "":
        st.warning("メールを入力してください")

    else:
        try:
            # 要約
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "user",
                        "content": f"""
以下のメールを3行以内で要約してください。

メール:
{email_text}
"""
                    }
                ]
            )

            summary = response.choices[0].message.content

            st.subheader("要約結果")
            st.write(summary)

            # 返信文案
            reply_response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "user",
                        "content": f"""
以下のメールに対する丁寧な返信文案を作成してください。

メール:
{email_text}
"""
                    }
                ]
            )

            reply_text = reply_response.choices[0].message.content

            st.subheader("返信文案")
            st.write(reply_text)

            # ToDo抽出
            todo_response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "user",
                        "content": f"""
以下のメールから、やるべきことを箇条書きで抽出してください。

メール:
{email_text}
"""
                    }
                ]
            )

            todo_text = todo_response.choices[0].message.content

            st.subheader("ToDo")
            st.write(todo_text)

        except Exception as e:
            st.error(f"エラーが発生しました: {e}")