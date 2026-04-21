# Student Performance Prediction System

Flask + Scikit-learn web application to predict whether a student will pass or fail based on academic and lifestyle inputs.

## Highlights

- User authentication (register, login, logout)
- CSV upload and dataset storage in SQLite
- Model training from web UI
- Real-time pass/fail prediction with confidence score
- Interactive analytics with Chart.js
- Prediction history and CSV export
- Accuracy band targeting between 80% and 90%

## Tech Stack

- Backend: Flask, SQLite
- ML: scikit-learn, pandas, numpy, joblib
- Frontend: HTML, CSS, Bootstrap 5, JavaScript, Chart.js

## Accuracy Policy

This project is configured to target a test accuracy band of 80% to 90%.

- Below 80%: model quality is considered too low
- Between 80% and 90%: acceptable production target
- Above 90%: flagged as possible overfitting

To reduce leakage and overfitting risk, leakage-prone columns are excluded during training.

## Quick Start

1. Open terminal in project root
2. Create and activate virtual environment
3. Install dependencies
4. Run app
5. Open browser

Windows commands:

python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py

App URL:

http://127.0.0.1:5000

## Typical Workflow

1. Register a user account
2. Upload CSV from dataset/student_performance.csv
3. Train model on Train page
4. Check accuracy metrics and confusion matrix
5. Make predictions on Predict page
6. Review analytics and history

## Project Structure

app_project/
- app.py
- model.py
- database.py
- requirements.txt
- dataset/
  - student_performance.csv
- templates/
  - base.html
  - login.html
  - register.html
  - dashboard.html
  - upload.html
  - train.html
  - predict.html
  - visualize.html
  - history.html
- static/
  - css/style.css
  - js/script.js

## Main Routes

- /login
- /register
- /dashboard
- /upload
- /train
- /predict
- /visualize
- /history

## API Endpoints

- POST /api/upload-csv
- POST /api/train-model
- POST /api/predict
- GET /api/stats
- GET /api/training-stats
- GET /api/predictions
- GET /api/download-report
- POST /api/clear-data

## Troubleshooting

- App not opening:
  - Ensure python app.py is running
  - Open http://127.0.0.1:5000
- Model not trained:
  - Upload CSV first, then train
- Unexpectedly high accuracy:
  - Check for leakage columns in custom datasets

## Notes

- Local SQLite database file is created automatically
- Trained model is saved under models/
- Uploaded data can be managed from the app UI

## Author

Archit Abiswal
