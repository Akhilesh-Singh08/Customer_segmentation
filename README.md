# Customer Segmentation

A simple customer segmentation project with a Flask backend and a static frontend. The backend uses a trained K-Means model to classify customers into segments based on age, annual income, and spending.

## Project Structure

- `backend/app.py` - Flask API that serves predictions
- `backend/train_model.py` - training script that rebuilds `model.pkl` and `scaler.pkl`
- `backend/Mall_Customers.csv` - dataset used for training
- `frontend/index.html` - UI
- `frontend/script.js` - frontend logic
- `frontend/style.css` - styling

## Requirements

Install Python dependencies:

```bash
pip install -r requirements.txt
```

## Run the Backend

From the project root:

```bash
python backend/app.py
```

The API runs on `http://127.0.0.1:5000`.

## Run the Frontend

Open `frontend/index.html` in a browser, or use a local static server such as VS Code Live Server.

## Re-train the Model

If you want to regenerate the saved model artifacts:

```bash
python backend/train_model.py
```

This recreates `backend/model.pkl` and `backend/scaler.pkl`.

## API

### `POST /predict`

Request body:

```json
{
  "age": 25,
  "income": 60000,
  "spending": 20000
}
```

Response example:

```json
{
  "cluster": 2,
  "segment": "Premium Customer",
  "description": "High Income • High Spending",
  "estimated_spending_score": 33.3
}
```

## Notes

- `backend/app.py` loads `model.pkl` and `scaler.pkl` from the backend folder, so the app works reliably no matter where you launch it from.
- `Flask-Cors` is enabled so the frontend can call the backend during local development.