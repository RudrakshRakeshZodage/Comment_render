# AI Comment Classifier API - Render Deployment

This folder contains everything needed to deploy the AI Comment Classifier to [Render](https://render.com/).

## Files
- `main.py`: The Flask API application.
- `requirements.txt`: Python dependencies.
- `clf.pkl`: Pre-trained classifier model.
- `vectorizer.pkl`: Pre-trained TF-IDF vectorizer.
- `gunicorn`: Web server for production.

## How to Deploy on Render

1. **Push to GitHub**:
   - Ensure this folder (or the whole project) is pushed to a GitHub repository.

2. **Create New Web Service on Render**:
   - Go to the Render Dashboard.
   - Click **New +** -> **Web Service**.
   - Connect your GitHub repository.

3. **Configure Settings**:
   - **Root Directory**: `render` (IMPORTANT: set this since the files are in a subfolder).
   - **Runtime**: `Python 3`.
   - **Build Command**: `pip install -r requirements.txt`.
   - **Start Command**: `gunicorn main:app`.

4. **Deploy**:
   - Click **Create Web Service**.
   - Wait for the deployment to finish.

## API Usage

**Endpoint**: `POST /predict`

**Request Body** (JSON):
```json
{
  "text": "Your comment text here"
}
```

**Response**:
```json
{
  "prediction": "AI",
  "confidence": 98.5,
  "is_ai": true
}
```
