# FashionFinder

FashionFinder is a visual fashion-similarity search application. Upload a clothing image to retrieve visually similar items from a collection of 46,994 images.

The project uses a pretrained **ResNet-50** model (optimized via **ONNX Runtime**) to create image embeddings and a **FAISS** index to search for nearest neighbors. Original images stay in Google Drive and are fetched on demand through the FastAPI backend. Images requested successfully are cached locally for later reuse.

---

## Features
- Upload an image using file selection or drag and drop.
- Find visually similar fashion images using vector similarity search.
- Choose how many results to return.
- Display similarity scores for returned images.
- Fetch result images from Google Drive on demand.
- Cache retrieved images locally to reduce repeated network requests.
- Lightweight production deployment with ONNX Runtime feature extraction and Docker containerization.

---

## Architecture
FashionFinder uses a frontend, a FastAPI backend, an ONNX-optimized ResNet-50 feature extractor, and a FAISS index to find visually similar fashion images.

| Component | Responsibility |
| :--- | :--- |
| **Frontend** (HTML, CSS, JavaScript) | Upload an image, configure query parameters, and display similar results |
| **FastAPI Backend** | Handle search requests, manage lifespan events, CORS, and serve images |
| **Pillow** | Validate and preprocess uploaded images |
| **ONNX ResNet-50** | Extract 2048-dimensional image embeddings efficiently |
| **FAISS** | Search for visually similar vectors in the precomputed index |
| **Image Mapping** | Map FAISS results to image IDs and Google Drive file IDs |
| **Image Service** | Fetch images from Google Drive on demand |
| **Local Image Cache** | Store fetched images for subsequent requests |

---

## Search Flow
1. The user uploads an image through the frontend interface.
2. FastAPI receives the image file and validates its format.
3. The ONNX ResNet-50 encoder extracts its feature embedding.
4. FAISS searches the index for nearest vectors.
5. The backend returns top matching image IDs and similarity scores.
6. The frontend requests matching images from the `/images/{image_id}` endpoint.
7. The image service checks the local disk cache; on a miss, it downloads from Google Drive and caches it.

> **Note:** Cached images can be reused offline. Uncached images require internet access to fetch from Google Drive.

---

## Project Structure

```text
fashion-similarity/
├── .venv/                         # Local Python virtual environment (not committed)
├── .gitattributes                 # Git LFS tracking configuration
├── artifacts/
│   ├── fashion_resnet50.faiss     # Precomputed FAISS vector index (Git LFS)
│   ├── fashion_mapping_drive.npz  # Mapping of image IDs to Drive file IDs (Git LFS)
│   ├── resnet50.onnx              # Exported ONNX ResNet-50 model (Git LFS)
│   └── resnet50.onnx.data         # ONNX weight binary data (Git LFS)
├── backend/
│   ├── __init__.py                # Marks backend as a Python package
│   ├── config.py                  # Project paths, artifact paths, cache settings
│   ├── image_service.py           # On-demand image fetching and local caching
│   ├── main.py                    # FastAPI app, lifecycle, CORS, health & API routes
│   ├── model.py                   # ONNX Runtime ResNet-50 encoder implementation
│   └── search.py                  # Loads FAISS & mapping; performs top-K search
├── cache/
│   └── images/                    # Downloaded-on-demand image cache (runtime)
├── frontend/
│   ├── index.html                 # Frontend layout and DOM structure
│   ├── script.js                  # Interactions, API requests, dynamic image loading
│   └── style.css                  # Responsive styling, upload area, result grid
├── notebooks/                     # Notebooks for dataset preparation and ONNX export
├── Dockerfile                     # Container configuration for production deployment
├── .gitignore                     # Git ignore rules
└── requirements.txt               # Pinned Python dependencies
```

---

## Component Details

| File / Folder | Responsibility |
| :--- | :--- |
| `backend/config.py` | Defines paths for FAISS index, ONNX weights, Drive mapping, cache directory, and settings. |
| `backend/model.py` | Loads the ONNX ResNet-50 session and generates 2048-d normalized embeddings. |
| `backend/search.py` | Loads FAISS index and `fashion_mapping_drive.npz` to execute vector searches. |
| `backend/image_service.py` | Resolves image IDs, handles local cache hits, and fetches cache misses from Drive. |
| `backend/main.py` | Initializes FastAPI, sets up CORS origins, and registers health/search endpoints. |
| `frontend/index.html` | Markup for image upload area, settings, and search result card layouts. |
| `frontend/style.css` | Styles layout, cards, and responsive mobile/desktop breakpoints. |
| `frontend/script.js` | Configures API URL, drag-and-drop file upload, and fetches result images. |
| `Dockerfile` | Multi-stage slim Docker build setup for containerized deployment (Koyeb / Render / Fly.io). |
| `artifacts/*` | Model artifacts and FAISS index tracked via Git LFS. |

---

## API Endpoints

| Method | Endpoint | Purpose |
| :--- | :--- | :--- |
| `GET` | `/` | Root health confirmation. |
| `GET` | `/health` | Returns backend operational status and FAISS index count. |
| `POST` | `/search?top_k=10` | Accepts image file and returns top-K nearest matching items. |
| `GET` | `/images/{image_id}` | Serves requested image from cache or downloads from Drive. |
| `GET` | `/docs` | Interactive Swagger API documentation. |

### Example Search Response
```json
{
  "query_filename": "query.jpg",
  "results": [
    {
      "image_id": 49,
      "image_path": "Dresses/10016.jpg",
      "drive_file_id": "GOOGLE_DRIVE_FILE_ID",
      "similarity": 1.0
    }
  ]
}
```

---

## Requirements & Git LFS Setup

- **Python 3.10+**
- **Git LFS** (Large File Storage) installed locally to handle files larger than 10MB in `artifacts/`.

Before cloning or committing, ensure Git LFS is installed:
```bash
git lfs install
```

---

## Run Locally

1. **Activate Virtual Environment:**
   ```powershell
   # Windows PowerShell
   .\.venv\Scripts\Activate.ps1
   ```

2. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the FastAPI Backend:**
   ```bash
   uvicorn backend.main:app --reload --port 8000
   ```
   - API: `http://127.0.0.1:8000`
   - Interactive Docs: `http://127.0.0.1:8000/docs`
   - Health Check: `http://127.0.0.1:8000/health`

4. **Serve Frontend:**
   Open `frontend/index.html` via VS Code Live Server or local HTTP server.  
   Set the backend URL in `frontend/script.js`:
   ```javascript
   const API_BASE_URL = "http://127.0.0.1:8000";
   ```

---

## Deployment Notes

### Docker / Cloud Hosting (Koyeb, Render, Fly.io)
1. Build and run using the provided `Dockerfile`:
   ```bash
   docker build -t fashion-finder .
   docker run -p 8000:8000 fashion-finder
   ```
2. Set `API_BASE_URL` in `frontend/script.js` to point to your live cloud service domain (e.g., `https://your-app.koyeb.app`).
3. Update `allow_origins` in `backend/main.py` to match your deployed frontend domain for CORS compliance.

---

## Technology Stack
- **Frontend:** HTML5, CSS3, JavaScript (ES6+)
- **API & Server:** FastAPI, Uvicorn
- **Inference Engine:** ONNX Runtime (ResNet-50)
- **Vector Index:** FAISS (CPU)
- **Image Source:** Google Drive
- **Storage & Tracking:** Local disk cache, Git LFS