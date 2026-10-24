import os

# Prevent ZeroGPU runtime from initializing
os.environ["SPACES_ZERO_GPU"] = "0"

import gradio as gr
from backend.main import app as fastapi_app

# Create a basic Gradio interface wrapper
demo = gr.Interface(
    fn=lambda x: x,
    inputs="text",
    outputs="text",
    title="Fashion Similarity API",
    description="FastAPI Backend running ONNX ResNet-50 + FAISS Vector Search",
)

# Mount FastAPI app into Gradio
app = gr.mount_gradio_app(fastapi_app, demo, path="/")

if __name__ == "__main__":
  # launch() starts the web server on 7860 and blocks execution to keep the container running
  demo.launch(server_name="0.0.0.0", server_port=7860)