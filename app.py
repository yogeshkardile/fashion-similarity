import spaces  # must be imported first, before onnxruntime / other heavy libs

import gradio as gr
import uvicorn
from backend.main import app as fastapi_app


@spaces.GPU
def echo(x):
    # Registered as a ZeroGPU function. Your real ONNX/FAISS logic
    # stays in backend.main and runs on CPU as before.
    return x


demo = gr.Interface(
    fn=echo,
    inputs="text",
    outputs="text",
    title="Fashion Similarity API",
    description="FastAPI Backend running ONNX ResNet-50 + FAISS Vector Search",
)

app = gr.mount_gradio_app(fastapi_app, demo, path="/")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=7860)