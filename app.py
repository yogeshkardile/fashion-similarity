import gradio as gr
from backend.main import app as fastapi_app

# 1. Create a minimal Gradio interface wrapper for mounted FastAPI app
demo = gr.Interface(
    fn=lambda x: x,
    inputs="text",
    outputs="text",
    title="Fashion Similarity API",
    description="FastAPI Backend running ONNX ResNet-50 + FAISS Vector Search",
)

# 2. Mount FastAPI application into Gradio
app = gr.mount_gradio_app(fastapi_app, demo, path="/")

# 3. Keep server alive when executed directly
if __name__ == "__main__":
  demo.launch(server_name="0.0.0.0", server_port=7860)