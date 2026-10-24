import os

# Disable ZeroGPU startup checks for CPU-only execution
os.environ["SPACES_ZERO_GPU"] = "0"

import gradio as gr
from backend.main import app as fastapi_app

# Create a minimal Gradio UI wrapper for your FastAPI app
demo = gr.Interface(
    fn=lambda x: x,
    inputs="text",
    outputs="text",
    title="Fashion Similarity API",
    description="FastAPI Backend running ONNX ResNet-50 + FAISS Vector Search",
)

# Mount FastAPI app into Gradio
app = gr.mount_gradio_app(fastapi_app, demo, path="/")

# Launch Gradio server to block process exit
if __name__ == "__main__":
  demo.launch(server_name="0.0.0.0", server_port=7860, prevent_thread_lock=True)
  # Block main thread so container remains alive
  import time

  while True:
    time.sleep(3600)