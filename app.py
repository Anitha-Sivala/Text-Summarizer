import gradio as gr
from transformers import pipeline

print("Loading model... please wait.")
summarizer = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")
print("Model loaded successfully!")


def summarize_text(text, max_length, min_length):
    if not text.strip():
        return "⚠️ Please enter some text to summarize."
    if len(text.split()) < 30:
        return "⚠️ Text is too short. Please enter at least 30 words."
    try:
        summary = summarizer(
            text,
            max_length=max_length,
            min_length=min_length,
            do_sample=False
        )
        return summary[0]['summary_text']
    except Exception as e:
        return f"❌ Error: {str(e)}"


custom_css = """
@import url('https://fonts.googleapis.com/css2?family=Source+Sans+Pro:wght@300;400;600;700&display=swap');
* { font-family: 'Source Sans Pro', sans-serif !important; }

body, .gradio-container {
    background: #1a1a2e !important;
    min-height: 100vh !important;
}
.gradio-container {
    max-width: 980px !important;
    margin: 0 auto !important;
    padding: 20px !important;
}

/* Textareas */
textarea {
    background: #1e293b !important;
    border: 1px solid #334155 !important;
    border-radius: 8px !important;
    color: #e2e8f0 !important;
    font-size: 0.92em !important;
    line-height: 1.6 !important;
    padding: 12px !important;
}
textarea:focus {
    border-color: #6366f1 !important;
}

/* Sliders */
input[type=range] { accent-color: #6366f1 !important; }

/* Summarize button */
button.primary {
    background: #5c6ef5 !important;
    border: none !important;
    border-radius: 8px !important;
    color: white !important;
    font-weight: 700 !important;
    font-size: 1em !important;
    box-shadow: 0 4px 15px rgba(92,110,245,0.4) !important;
    padding: 13px !important;
}
button.primary:hover { background: #4a5ce0 !important; }

/* Clear button */
button.secondary {
    background: #1e293b !important;
    border: 1px solid #334155 !important;
    border-radius: 8px !important;
    color: #94a3b8 !important;
    font-weight: 500 !important;
}
button.secondary:hover { background: #273548 !important; }

/* Labels */
label { color: #7c85f5 !important; font-weight: 700 !important; }

footer { display: none !important; }
"""

with gr.Blocks(css=custom_css, title="Text Summarizer", theme=gr.themes.Base()) as demo:

    # ── Hero Banner ──
    gr.HTML("""
    <div style="background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
                border-radius: 20px; padding: 44px 40px; text-align: center;
                box-shadow: 0 20px 60px rgba(15,52,96,0.3); margin-bottom: 28px;
                border: 1px solid rgba(99,179,237,0.15);">
        <div style="display:inline-block; background:rgba(99,179,237,0.15);
                    border:1px solid rgba(99,179,237,0.3); color:#63b3ed;
                    font-size:0.75em; padding:4px 14px; border-radius:20px;
                    margin-bottom:16px; font-weight:600; letter-spacing:1px;
                    text-transform:uppercase;">
            ✦ AI Powered
        </div>
        <h1 style="color:#ffffff; font-size:2.5em; font-weight:700;
                   margin:0 0 10px 0; letter-spacing:-0.5px;">
            Text Summarizer
        </h1>
        <p style="color:#94a3b8; font-size:1em; margin:0;">
            Transform long articles into clear, concise summaries using state-of-the-art AI
        </p>
    </div>
    """)

    # ── App Area ──
    with gr.Group():
        with gr.Row():

            # Left - Input
            with gr.Column():
                gr.HTML(
                    "<div style='font-size:0.82em; font-weight:700; color:#7c85f5;"
                    "text-transform:uppercase; letter-spacing:0.8px;"
                    "background:#2d2f8f; padding:4px 12px; border-radius:6px;"
                    "display:inline-block; margin-bottom:10px;'>📄 Input Text</div>"
                )
                input_text = gr.Textbox(
                    lines=12,
                    placeholder="Paste your text here (minimum 30 words)...",
                    label="",
                    show_label=False
                )
                with gr.Row():
                    max_len = gr.Slider(50, 300, value=130, step=10, label="Max Summary Length")
                    min_len = gr.Slider(10, 100, value=30, step=5, label="Min Summary Length")
                summarize_btn = gr.Button("✨ Summarize", variant="primary")
                clear_btn = gr.Button("🗑️ Clear", variant="secondary")

            # Right - Output
            with gr.Column():
                gr.HTML(
                    "<div style='font-size:0.82em; font-weight:700; color:#7c85f5;"
                    "text-transform:uppercase; letter-spacing:0.8px;"
                    "background:#2d2f8f; padding:4px 12px; border-radius:6px;"
                    "display:inline-block; margin-bottom:10px;'>✨ Summary Output</div>"
                )
                output_text = gr.Textbox(
                    lines=12,
                    label="",
                    show_label=False,
                    placeholder="Your AI-generated summary will appear here...",
                    interactive=False
                )

    summarize_btn.click(fn=summarize_text, inputs=[input_text, max_len, min_len], outputs=output_text)
    clear_btn.click(fn=lambda: ("", ""), outputs=[input_text, output_text])

if __name__ == "__main__":
    demo.launch()