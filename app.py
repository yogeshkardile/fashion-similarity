import os

# Disable ZeroGPU startup checks for CPU-only execution
os.environ["SPACES_ZERO_GPU"] = "0"

import gradio as gr
from backend.main import app as fastapi_app

# Minimal Gradio interface
demo = gr.Interface(
    fn=lambda x: x,
    inputs="text",
    outputs="text",
    title="Fashion Similarity API",
    description="FastAPI Backend running ONNX ResNet-50 + FAISS Vector Search",
)

# Mount FastAPI app onto Gradio
app = gr.mount_gradio_app(fastapi_app, demo, path="/")

if __name__ == "__main__":
  # Disable SSR to prevent Node.js port routing conflicts with FastAPI
  demo.launch(server_name="0.0.0.0", server_port=7860, ssr=False)