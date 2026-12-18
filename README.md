
# FashionFinder – Visual Fashion Similarity Search

FashionFinder is an AI-powered visual search application that helps users discover visually similar fashion items by uploading a clothing image.

The application uses a pretrained **ResNet-50** model, optimized with **ONNX Runtime**, to extract image embeddings and **FAISS** to perform efficient similarity search across a collection of **46,994 fashion images**.

Original images are stored in Google Drive and fetched on demand through the FastAPI backend. Successfully retrieved images are cached locally to reduce repeated network requests and improve response times.

## Features

- **Image-Based Search:** Upload a clothing image to discover visually similar fashion items.
- **Drag-and-Drop Upload:** Select images using file selection or drag and drop.
- **Deep Learning Feature Extraction:** Extract 2048-dimensional image embeddings using pretrained ResNet-50.
- **ONNX Optimization:** Run feature extraction using ONNX Runtime for efficient inference.
- **Vector Similarity Search:** Use FAISS to find nearest image embeddings.
- **Configurable Results:** Choose the number of similar images to retrieve.
- **Similarity Scores:** Display similarity scores for retrieved results.
- **On-Demand Image Fetching:** Retrieve original images from Google Drive when requested.
- **Local Image Caching:** Cache successfully retrieved images to reduce repeated downloads.
- **Containerized Deployment:** Docker-based backend deployment.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML5, CSS3, JavaScript |
| Backend | Python, FastAPI |
| Deep Learning Model | ResNet-50 |
| Inference Runtime | ONNX Runtime |
| Vector Search | FAISS CPU |
| Image Processing | Pillow |
| Image Storage | Google Drive |
| Local Caching | Disk-based Image Cache |
| Model Artifacts | Git LFS |
| Deployment | Docker |

## Dataset and Model

| Property | Details |
|---|---|
| Image Collection | 46,994 images |
| Feature Extractor | Pretrained ResNet-50 |
| Embedding Dimension | 2048 |
| Inference Runtime | ONNX Runtime |
| Vector Index | FAISS |
| Image Storage | Google Drive |

The ResNet-50 model extracts visual feature representations from clothing images. These embeddings are used to identify visually similar items through nearest-neighbor search.

## System Architecture

FashionFinder follows a modular architecture that separates image processing, feature extraction, vector search, and image retrieval.

### Architecture Diagram

```mermaid
flowchart TB
    U[User] --> F[Frontend<br/>HTML CSS JavaScript]
    F --> API[FastAPI Backend]

    API --> V[Image Validation<br/>Pillow]
    V --> M[ONNX Runtime<br/>ResNet-50 Encoder]
    M --> E[2048-D Image Embedding]

    E --> S[FAISS Similarity Search]
    S --> IDX[(Precomputed FAISS Index)]
    IDX --> MAP[Image Mapping]
    MAP --> R[Top-K Similar Results]

    R --> F

    F --> IMG[Image Request API]
    IMG --> CACHE{Image in Local Cache?}

    CACHE -->|Yes| LOCAL[Serve Cached Image]
    CACHE -->|No| DRIVE[Fetch Image from Google Drive]
    DRIVE --> SAVE[Save Image to Local Cache]
    SAVE --> LOCAL

    LOCAL --> F
```

### Core Components

**1. Frontend**

- Provides the image upload interface.
- Supports file selection and drag-and-drop functionality.
- Allows users to configure the number of search results.
- Displays similar fashion images and similarity scores.
- Requests result images from the backend.

**2. FastAPI Backend**

- Handles incoming image search requests.
- Validates uploaded images.
- Coordinates feature extraction and similarity search.
- Returns matching image IDs and similarity information.
- Provides endpoints for retrieving original images.

**3. Image Preprocessing**

- Uses Pillow to validate and preprocess uploaded images.
- Converts images into the format expected by the ResNet-50 model.
- Prepares image tensors for feature extraction.

**4. Feature Extraction – ResNet-50 + ONNX Runtime**

- Uses a pretrained ResNet-50 model as a visual feature extractor.
- Generates 2048-dimensional feature embeddings.
- Uses ONNX Runtime for optimized model inference.
- Normalizes embeddings before similarity search.

**5. FAISS Vector Search**

- Loads the precomputed FAISS index.
- Compares the query embedding against stored image embeddings.
- Retrieves the nearest neighbors based on vector similarity.
- Returns the top-K matching image IDs.

**6. Image Mapping**

- Maps FAISS result positions to image identifiers.
- Resolves image identifiers to their corresponding Google Drive file IDs.
- Connects vector search results with the original image collection.

**7. Image Retrieval and Caching**

- Fetches original images from Google Drive on demand.
- Checks the local cache before downloading an image.
- Saves successfully retrieved images for future requests.
- Serves cached images without requiring another Drive request.

## Search Workflow

The application performs visual similarity search in two stages: feature-based retrieval and original image delivery.

### 1. Visual Similarity Search

```mermaid
flowchart TD
    A[User Uploads Clothing Image] --> B[Frontend Sends Image]
    B --> C[FastAPI Receives Request]
    C --> D[Validate and Preprocess Image]
    D --> E[ONNX ResNet-50]
    E --> F[Extract 2048-D Embedding]
    F --> G[Normalize Embedding]
    G --> H[Search FAISS Index]
    H --> I[Retrieve Top-K Nearest Neighbors]
    I --> J[Resolve Image IDs]
    J --> K[Return Results and Similarity Scores]
    K --> L[Display Results in Frontend]
```

### 2. Result Image Retrieval

```mermaid
flowchart TD
    A[Frontend Requests Result Image] --> B["GET /images/image_id"]
    B --> C{Image Exists in Cache?}
    C -->|Yes| D[Serve Cached Image]
    C -->|No| E[Resolve Google Drive File ID]
    E --> F[Fetch Image from Google Drive]
    F --> G[Save Image to Local Cache]
    G --> D
    D --> H[Display Image in Frontend]
```

> **Note:** Cached images can be reused without contacting Google Drive. Images that have not been cached require internet access for retrieval.

## Project Structure

```text
fashion-similarity/
│
├── artifacts/
│   ├── fashion_resnet50.faiss
│   ├── fashion_mapping_drive.npz
│   ├── resnet50.onnx
│   └── resnet50.onnx.data
│
├── backend/
│   ├── __init__.py
│   ├── config.py
│   ├── image_service.py
│   ├── main.py
│   ├── model.py
│   └── search.py
│
├── cache/
│   └── images/
│
├── frontend/
│   ├── index.html
│   ├── script.js
│   └── style.css
│
├── notebooks/
│   └── Dataset preparation and model export notebooks
│
├── Dockerfile
├── .gitattributes
├── .gitignore
└── requirements.txt
```

### Important Files and Responsibilities

| File | Responsibility |
|---|---|
| `backend/config.py` | Defines application paths, artifact locations, and cache settings. |
| `backend/model.py` | Loads the ONNX ResNet-50 model and generates image embeddings. |
| `backend/search.py` | Loads FAISS and image mapping artifacts and performs similarity search. |
| `backend/image_service.py` | Handles Google Drive image retrieval and local caching. |
| `backend/main.py` | Initializes FastAPI and registers application endpoints. |
| `frontend/index.html` | Defines the image upload interface and result layout. |
| `frontend/style.css` | Provides responsive application styling. |
| `frontend/script.js` | Handles image uploads, API requests, and dynamic result rendering. |
| `Dockerfile` | Defines the containerized backend environment. |
| `artifacts/` | Contains the pretrained model, FAISS index, and image mapping files. |

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Returns the root endpoint response. |
| `GET` | `/health` | Checks backend status and FAISS index information. |
| `POST` | `/search?top_k=10` | Accepts an image and returns the top-K similar items. |
| `GET` | `/images/{image_id}` | Retrieves an image from cache or Google Drive. |
| `GET` | `/docs` | Opens interactive Swagger API documentation. |

### Example Search Request

**POST** `/search?top_k=10`

Upload an image using `multipart/form-data`.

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

## Requirements

- Python 3.10 or higher
- Git
- Git LFS
- Internet connection for uncached Google Drive images

### Git LFS Setup

Large model and vector index artifacts are tracked using Git LFS.

Install Git LFS and initialize it:

```bash
git lfs install
```

When cloning the repository:

```bash
git clone https://github.com/yogeshkardile/fashion-similarity.git
cd fashion-similarity
```

Ensure the required artifacts are downloaded:

```bash
git lfs pull
```

## Run Locally

### 1. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Start the FastAPI Backend

```bash
uvicorn backend.main:app --reload --port 8000
```

Backend:

`http://127.0.0.1:8000`

Interactive API Documentation:

`http://127.0.0.1:8000/docs`

Health Check:

`http://127.0.0.1:8000/health`

### 4. Start the Frontend

Open `frontend/index.html` using VS Code Live Server or serve the frontend through a local HTTP server:

```bash
cd frontend
python -m http.server 5500
```

Open:

`http://127.0.0.1:5500`

Configure the backend URL in `frontend/script.js`:

```javascript
const API_BASE_URL = "http://127.0.0.1:8000";
```

## Docker Deployment

FashionFinder includes a Dockerfile for containerized backend deployment.

### Build the Docker Image

```bash
docker build -t fashion-finder .
```

### Run the Container

```bash
docker run -p 8000:8000 fashion-finder
```

For cloud deployment:

- Configure the frontend API URL to point to the deployed backend.
- Update FastAPI CORS settings to allow the deployed frontend origin.
- Ensure the required model and FAISS artifacts are available inside the container.
- Configure persistent storage if cached images must survive container restarts.

Potential hosting platforms include Koyeb, Render, and Fly.io, subject to their current resource and storage limits.

## Storage and Artifact Management

FashionFinder uses different storage mechanisms for model artifacts, original images, and cached images.

| Data | Storage |
|---|---|
| FAISS Index | `artifacts/fashion_resnet50.faiss` |
| Image Mapping | `artifacts/fashion_mapping_drive.npz` |
| ONNX Model | `artifacts/resnet50.onnx` and associated weights |
| Original Images | Google Drive |
| Retrieved Image Cache | `cache/images/` |

**Important:** The original image collection is not stored inside the application. Google Drive is used as the source for on-demand image retrieval.

Git LFS is used to track large model and index artifacts.

*FashionFinder demonstrates the practical application of computer vision, deep learning feature extraction, vector similarity search, and efficient image retrieval in a real-world fashion discovery application.*
