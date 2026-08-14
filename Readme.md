# AI Content Moderation System

## 📌 Overview
This repository contains a **full‑stack AI Content Moderation System** built with a **React (Vite) frontend** and a **FastAPI backend**. The application receives a user‑generated post, runs a simple classification (SAFE, UNSAFE/REVIEW, BLOCKED) and returns a confidence score. All moderation requests are persisted in a **SQLite** database for later inspection.

## 🎯 Objective
Create a clean, responsive UI that allows users to:
- Enter a post in a textarea with a live character counter.
- Submit the post and see an instant moderation result with colour‑coded labels.
- View confidence scores and a history of past moderation attempts.

The backend provides a REST API to classify posts, store results, and retrieve moderation history.

## 🚀 Features
- **Content Classification** – placeholder rule‑based classifier (replace with an ML model later).
- **Result Badge** – SAFE (green), UNSAFE/REVIEW (orange), BLOCKED (red).
- **Confidence Score** – displayed as a percentage.
- **Character Counter** – live count with max length enforcement.
- **Loading & Error States** – spinner overlay and toast notifications.
- **Responsive Design** – mobile‑first layout with smooth transitions.
- **History View** – list of past posts with timestamps, labels, and scores.
- **CORS Enabled** – frontend can communicate with the backend out‑of‑the‑box.

## 🛠️ Tech Stack
- **Frontend:** React 18, Vite, Axios, vanilla CSS (modern gradient/glassmorphism styling).
- **Backend:** FastAPI, Python 3.13, SQLAlchemy, SQLite, Pydantic.

## 📦 Installation
### Prerequisites
- **Node.js** (>= 20) and **npm**.
- **Python** (>= 3.10) with `pip`.

### Backend Setup
```bash
# Navigate to the project root
cd "C:/Users/indir/OneDrive/Desktop/django basic/AI Content"
# (optional) create a virtual environment
python -m venv venv
source venv/Scripts/activate  # on Windows
pip install -r backend/requirements.txt
# Run the FastAPI server
uvicorn backend/app/main:app --reload --host 0.0.0.0 --port 8000
```
The API will be available at `http://localhost:8000`.

### Frontend Setup
```bash
cd frontend
npm install   # installs React, Vite, Axios, etc.
npm run dev   # starts the Vite dev server (usually http://localhost:5173)
```
The frontend will automatically proxy requests to the backend.

## 📡 API Endpoints
| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/moderate` | Accepts JSON `{ "content": "..." }`, classifies the text, stores it, and returns `{ id, content, label, confidence, timestamp }`. |
| `GET`  | `/history`  | Returns a list of previously moderated posts. Supports `skip` and `limit` query parameters for pagination. |

### Example Request (cURL)
```bash
curl -X POST http://localhost:8000/moderate \
  -H "Content-Type: application/json" \
  -d '{"content":"This is a test post"}'
```

## 🎨 Styling & UI Details
- **Colors:** Dark background `#0a0a0a` with accent gradient `linear-gradient(135deg, #0f9b0f, #00bcd4)`.
- **Badges:**
  - SAFE – `#28a745` (green)
  - UNSAFE/REVIEW – `#ffc107` (amber)
  - BLOCKED – `#dc3545` (red)
- **Animations:** Subtle fade‑in for results, spinner rotation for loading.

## 📚 Usage Flow
1. Open the frontend in a browser.
2. Type a post into the textarea; the character counter updates.
3. Click **Submit** – the UI shows a loading spinner.
4. The result badge appears with the label and confidence.
5. Navigate to the **History** tab to see all past submissions.

## 🤝 Contributing
Feel free to fork the repo and submit pull requests. Typical contribution steps:
1. Create a feature branch.
2. Implement changes (e.g., replace the placeholder classifier with a real model).
3. Update documentation and tests.
4. Open a PR describing the changes.

## 📄 License
This project is licensed under the **MIT License** – see the `LICENSE` file for details.

---
*Built with ❤️ by the AI Content Moderation team.*
