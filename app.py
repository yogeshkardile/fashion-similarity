import gradio as gr
from backend.main import app as fastapi_app

# Mount your existing FastAPI backend inside Gradio
demo = gr.mount_gradio_app(
    fastapi_app, gr.Interface(fn=lambda x: x, inputs="text", outputs="text"), path="/"
)

if __name__ == "__main__":
  import uvicorn

  uvicorn.run(fastapi_app, host="0.0.0.0", port=7860)