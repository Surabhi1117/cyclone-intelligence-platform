# Tropical Cyclone AI Pipeline

A real-time system for collecting tropical cyclone data, performing AI-based analysis, and displaying storm information through a web dashboard.

The project combines a continuous data ingestion worker, a PyTorch inference pipeline, a FastAPI backend, and a React dashboard. It supports cyclone identification, pattern classification, track and intensity forecasting, and visualization of model outputs.

## 1. Overview

The system processes meteorological data through the following stages:

```text
External Data Feeds
        |
        v
Data Ingestion Worker
        |
        v
Data Validation and Deduplication
        |
        v
Satellite Preprocessing
        |
        v
AI Inference Engine
        |
        v
Physics-Based Verification
        |
        v
FastAPI Backend
        |
        v
WebSocket / REST API
        |
        v
React Dashboard
```

The ingestion, inference, backend, and frontend components are maintained separately. The dashboard receives updates through the backend API and a centralized WebSocket connection (`/ws/live-feed`).

## 2. Key Features

### Data Ingestion
- Integration with NOAA IBTrACS historical cyclone data.
- Continuous monitoring and processing of incoming data.
- Synthetic meteorological data generation for development and testing.
- SHA-256-based file deduplication.
- SQLite-based ingestion audit logging.

### Satellite Data Processing
- Multi-spectral satellite image preprocessing.
- Configured 1000 km × 1000 km spatial cropping.
- Generation of 128 × 128 input tensors.
- Image normalization and colormap generation.

### AI-Based Cyclone Analysis

The deep learning pipeline combines spatial feature extraction and temporal sequence modeling.

The model supports multiple prediction tasks:

- Cyclone genesis identification.
- Cyclone pattern classification.
- Cyclone intensity category classification.
- Storm trajectory forecasting.
- Intensity forecasting.

The spatial encoder uses a CNN with spatial attention, while the temporal transformer processes sequential meteorological information.

### Physics-Based Verification

The `physics.py` module performs additional checks on model predictions using:

- Atkinson-Holliday wind-pressure relationship.
- Kinematic acceleration constraints.
- Detection of physically inconsistent prediction outputs.

The wind-pressure relationship used in the verification module is:

\[
V_{max} = 6.7(1010 - P_{min})^{0.644}
\]

These checks provide an additional layer of validation but do not guarantee forecast accuracy.

### Grad-CAM Visualization

The platform uses Grad-CAM to visualize the spatial regions influencing model predictions.

The generated heatmaps can be used to inspect important cyclone structures, including eyewalls and spiral convective rainbands.

### Interactive Dashboard

The React dashboard provides different widgets for monitoring cyclone activity:

| Component | Description |
|---|---|
| Trajectory Map | Displays storm locations, historical tracks, and forecast paths |
| Satellite Viewer | Displays satellite imagery and Grad-CAM overlays |
| Telemetry Card | Displays storm intensity, pressure, and classification information |
| Forecast Charts | Visualizes intensity and pressure predictions |
| Ingestion Log | Displays ingestion events and processing information |

The dashboard also supports widget customization, storm selection, and live data updates.

## 3. System Architecture

The platform consists of four main layers:

**Data Layer:** Collects and preprocesses satellite and historical cyclone data.

**AI Layer:** Performs spatial feature extraction, temporal analysis, multi-task prediction, and physics-based verification.

**Backend Layer:** Uses FastAPI to expose endpoints and manage communication between the inference pipeline and frontend.

**Frontend Layer:** Uses React to display cyclone information, satellite imagery, forecasts, and ingestion activity.

The WebSocket connection ensures that incoming updates can be distributed to the dashboard without requiring continuous manual refreshes.

## 4. Project Structure

```text
tropical-cyclone-ai/
│
├── backend/
│   ├── api/
│   │   ├── routes/
│   │   │   ├── storms.py
│   │   │   └── ingest.py
│   │   ├── websocket.py
│   │   └── main.py
│   │
│   ├── core/
│   │   ├── models/
│   │   │   ├── spatial_encoder.py
│   │   │   ├── temporal_transformer.py
│   │   │   └── cyclone_model.py
│   │   ├── physics.py
│   │   └── inference_engine.py
│   │
│   ├── worker/
│   │   ├── ingestion_stream.py
│   │   ├── satellite_cropper.py
│   │   └── data_fetcher.py
│   │
│   ├── config.py
│   ├── requirements.txt
│   ├── test_e2e.py
│   ├── run_worker.py
│   └── Dockerfile
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── widgets/
│   │   │   │   ├── TrajectoryMap.jsx
│   │   │   │   ├── SatelliteViewer.jsx
│   │   │   │   ├── TelemetryCard.jsx
│   │   │   │   ├── ForecastCharts.jsx
│   │   │   │   └── IngestionLog.jsx
│   │   │   │
│   │   │   ├── layout/
│   │   │   │   ├── Header.jsx
│   │   │   │   └── DynamicGrid.jsx
│   │   │   │
│   │   │   └── ui/
│   │   │
│   │   ├── context/
│   │   │   ├── DashboardContext.jsx
│   │   │   └── WebSocketContext.jsx
│   │   │
│   │   ├── hooks/
│   │   │   └── useLiveCycloneData.js
│   │   │
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   │
│   ├── package.json
│   ├── tailwind.config.js
│   ├── vite.config.js
│   ├── nginx.conf
│   └── Dockerfile
│
└── docker-compose.yml
```

## 5. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python, JavaScript |
| Deep Learning | PyTorch |
| Model Architecture | CNN, Spatial Attention, Transformer |
| Backend | FastAPI |
| Frontend | React.js, Vite |
| Styling | Tailwind CSS |
| Data Visualization | Recharts |
| Maps | Leaflet |
| Communication | REST API, WebSockets |
| Database | SQLite |
| Data Processing | NumPy, Pandas |
| Deployment | Docker, Docker Compose |

## 6. Installation and Setup

### Prerequisites

Make sure the following tools are installed:

- Python and pip
- Node.js and npm
- Git
- Docker and Docker Compose (optional)

### Method 1: Local Development

**Step 1: Clone the repository**

```bash
git clone https://github.com/Surabhi1117/cyclone-intelligence-platform.git

cd cyclone-intelligence-platform
```

**Step 2: Start the backend**

```bash
cd backend

pip install -r requirements.txt

python api/main.py
```

The backend will be available at:

- API: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- Health Check: http://localhost:8000/api/health
- WebSocket: ws://localhost:8000/ws/live-feed

**Step 3: Start the frontend**

Open a new terminal:

```bash
cd frontend

npm install

npm run dev
```

Open the URL displayed by Vite, usually:

```text
http://localhost:5173
```

Make sure the frontend API and WebSocket configuration points to the running backend.

### Method 2: Docker Deployment

From the project root directory, execute:

```bash
docker-compose up --build
```

Once the containers are running:

- Dashboard: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs

To stop the containers:

```bash
docker-compose down
```

## 7. Testing and Verification

The project includes an automated end-to-end testing script.

Run the following commands:

```bash
cd backend

python test_e2e.py
```

The test suite covers:

1. Backend health checks and active storm retrieval across the configured ocean basins.
2. Spatial tensor metadata and multi-task model inference.
3. Grad-CAM generation and physics verification.
4. WebSocket connection and live data communication.
5. Manual satellite ingestion triggers and event broadcasting.
6. Duplicate file detection and SQLite audit logging.

## 8. Data Sources

The project uses the following meteorological data resource:

- [NOAA IBTrACS – International Best Track Archive for Climate Stewardship](https://www.ncei.noaa.gov/products/international-best-track-archive)

## 9. Future Improvements

Some possible areas for further development include:

- Integration of additional real-time satellite data sources.
- Training and evaluation using larger historical cyclone datasets.
- Uncertainty estimation for track and intensity predictions.
- Additional environmental and oceanographic parameters.
- Scalable cloud deployment for continuous processing.
