# AI 自傳修飾小幫手

期末上機考｜題目三：AI 自傳修飾小幫手。
使用 Groq 免費方案（`openai/gpt-oss-20b`）將自傳或申請動機改寫為指定語氣，並提供修改建議。

## 本機執行方式
1. 安裝套件：`pip install -r requirements.txt`
2. 複製 `.env.example` 為 `.env`，並填入自己的 `GROQ_API_KEY`（請勿 commit `.env`）
3. 啟動程式：`python app.py`
## 系統架構
- `config.py`：設定層，存放語氣清單、字數上下限、建議條數與模型名稱。
- `ai_client.py`：AI 呼叫層，讀取 API key、組出指令、呼叫 Groq，並提供假的 AI（`fake_ai`）。
- `service.py`：應用邏輯層，負責輸入檢查、字數計算、解析 AI 回覆與組合訊息。
- `app.py`：介面層，使用 Gradio 建立網頁畫面與操作流程。