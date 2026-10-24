FROM python:3.10-slim

# System libraries needed by FAISS and Pillow
RUN apt-get update && apt-get install -y \
    build-essential \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# HF Spaces runs containers as UID 1000
RUN useradd -m -u 1000 user
USER user
ENV PATH="/home/user/.local/bin:$PATH"

WORKDIR /home/user/app

COPY --chown=user requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY --chown=user artifacts/ ./artifacts/
COPY --chown=user backend/ ./backend/

RUN mkdir -p cache/images

EXPOSE 7860
import spaces  # import first

import gradio as gr
from PIL import Image
# import your real search logic from the backend, e.g.:
# from backend.main import find_similar_items


@spaces.GPU
def search(image: Image.Image):
    # Call your existing ONNX + FAISS code here.
    # results = find_similar_items(image)
    # return results
    return "not wired up yet"


demo = gr.Interface(
    fn=search,
    inputs=gr.Image(type="pil"),
    outputs="json",
    title="Fashion Similarity API",
    api_name="search",
)

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)
# 1 worker to avoid doubling RAM usage
CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "7860", "--workers", "1"]