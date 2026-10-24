import spaces

@spaces.GPU
def _gpu_placeholder():
    return None

import gradio as gr
import uvicorn
from backend.main import app as fastapi_app
import spaces

demo = gr.Interface(
    fn=lambda x: x,
    inputs="text",
    outputs="text",
    title="Fashion Similarity API",
    description="FastAPI Backend running ONNX ResNet-50 + FAISS Vector Search",
)

app = gr.mount_gradio_app(fastapi_app, demo, path="/")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=7860)