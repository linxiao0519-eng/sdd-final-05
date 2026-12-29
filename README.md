# AI 自傳修飾小幫手

期末上機考｜題目三：AI 自傳修飾小幫手。
使用 Groq 免費方案（`openai/gpt-oss-20b`）將自傳或申請動機改寫為指定語氣，並提供修改建議。

## 本機執行方式
1. 安裝套件：`pip install -r requirements.txt`
2. 複製 `.env.example` 為 `.env`，並填入自己的 `GROQ_API_KEY`（請勿 commit `.env`）
3. 啟動程式：`python app.py`