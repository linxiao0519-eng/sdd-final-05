import gradio as gr
from config import TONES
from service import rewrite_bio


def handle_rewrite(text: str, tone: str):
    return rewrite_bio(text, tone)


def build_demo() -> gr.Blocks:
    with gr.Blocks(title="AI 自傳修飾小幫手") as demo:
        gr.Markdown("# AI 自傳修飾小幫手")
        gr.Markdown("使用說明：貼上 50–800 字的自傳或申請動機，選擇語氣後點擊「開始改寫」。")
        text_input = gr.Textbox(
            label="原文（50–800 字）",
            lines=8,
            placeholder="請貼上自傳或申請動機...",
        )
        tone_dropdown = gr.Dropdown(
            choices=TONES,
            value=TONES[0],
            label="選擇語氣",
        )
        submit_btn = gr.Button("開始改寫", variant="primary")
        status_output = gr.Textbox(label="訊息", interactive=False)
        rewrite_output = gr.Textbox(label="改寫結果", lines=8, interactive=False)
        suggestions_output = gr.Textbox(label="修改建議", lines=4, interactive=False)

        submit_btn.click(
            fn=handle_rewrite,
            inputs=[text_input, tone_dropdown],
            outputs=[status_output, rewrite_output, suggestions_output],
        )
    return demo


if __name__ == "__main__":
    demo = build_demo()
    demo.launch()