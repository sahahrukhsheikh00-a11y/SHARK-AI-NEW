
import gradio as gr
import asyncio
import edge_tts
import os
import tempfile

async def make_voice(text):
    path = tempfile.mktemp(suffix=".mp3")
    communicate = edge_tts.Communicate(text, "hi-IN-MadhurNeural")
    await communicate.save(path)
    return path

def generate(text):
    if not text.strip():
        raise gr.Error("Please enter your script.")
    return asyncio.run(make_voice(text))

with gr.Blocks(title="SHARK AI") as demo:
    gr.Markdown("# 🦈 SHARK AI")
    gr.Markdown("Your free AI video maker")
    script = gr.Textbox(
        label="Enter your video script",
        lines=8,
        placeholder="Write your story here..."
    )
    btn = gr.Button("Generate Voice")
    output = gr.Audio(label="Generated Hindi Voice")
    btn.click(generate, inputs=script, outputs=output)

demo.launch()
