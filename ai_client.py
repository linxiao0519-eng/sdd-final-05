import os
from dotenv import load_dotenv
from groq import Groq
from config import MODEL_NAME

load_dotenv()


def build_prompt(text: str, tone: str) -> str:
    return (
        f"請將以下自傳或申請動機以「{tone}」的語氣改寫得更通順，並提供 3 條修改建議。\n"
        "不要捏造原文沒有的經歷。\n"
        "請嚴格依照以下格式回覆：\n"
        "改寫：\n"
        "<改寫後的全文，可以分段>\n"
        "建議：<第一條建議>\n"
        "建議：<第二條建議>\n"
        "建議：<第三條建議>\n\n"
        f"原文：\n{text}"
    )

def call_ai(text: str, tone: str) -> str:
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("Missing GROQ_API_KEY")
    client = Groq(api_key=api_key)
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": build_prompt(text, tone)}],
    )
    return response.choices[0].message.content or ""


def fake_ai(text: str, tone: str) -> str:
    return (
        f"改寫：\n這是一段以「{tone}」語氣修飾後的自傳內容。\n{text.strip()}\n"
        "建議：可再補充具體的專題或實習成果。\n"
        "建議：句首轉折詞可以更精簡。\n"
        "建議：結尾可加強申請動機與未來規劃。"
    )