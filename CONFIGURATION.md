# 🔧 CONFIGURATION GUIDE

## Student Performance Prediction System - Configuration

This guide explains how to configure various aspects of the application.

---

## 📝 Flask Configuration

### File: `app.py` (Lines 1-25)

```python
# Flask Configuration
app.config['UPLOAD_FOLDER'] = 'dataset'  # Where to store uploaded files
app.secret_key = 'student_performance_secret_key_2024'  # Session encryption key
app.run(debug=True, host='127.0.0.1', port=5000)  # Server settings
```

### Change Debug Mode
**Development** (Debug ON - Auto-reload):
```python
app.run(debug=True)
```

**Production** (Debug OFF - Manual restart):
```python
app.run(debug=False)
```

### Change Server Host
**Local Only** (default):
```python
app.run(host='127.0.0.1')
```

**Allow Remote Access**:
```python
app.run(host='0.0.0.0')
```

### Change Server Port
**Default Port 5000**:
```python
app.run(port=5000)
```

**Custom Port**:
```python
app.run(port=8080)
```

---

## 🤖 Machine Learning Configuration

### File: `model.py` (Lines ~90-110)

```python
# Random Forest Classifier Settings
self.model = RandomForestClassifier(
    n_estimators=100,        # Number of trees
    max_depth=15,            # Maximum tree depth
    min_samples_split=5,     # Minimum samples to split
    min_samples_leaf=2,      # Minimum samples in leaf
    random_state=42,         # Random seed
    n_jobs=-1               # Use all processors
)
```

### Adjust Model Complexity

**Faster Training, Less Accurate**:
```python
RandomForestClassifier(
    n_estimators=50,
    max_depth=10,
    min_samples_split=10
)
```

**Slower Training, More Accurate**:
```python
RandomForestClassifier(
    n_estimators=200,
    max_depth=20,
    min_samples_split=2
)
```

### Train-Test Split

**File: `model.py` (Line ~125)**

Default: 80% training, 20% testing
```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
```

**Change to 70/30 Split**:
```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)
```

---

## 💾 Database Configuration

### File: `database.py` (Line 25)

```python
def __init__(self, db_path='database.db'):
    self.db_path = db_path  # Database location
```

**Change Database Location**:
```python
def __init__(self, db_path='data/student_data.db'):
    self.db_path = db_path
```

**SQLite Settings**:
```python
conn = sqlite3.connect(self.db_path)
conn.row_factory = sqlite3.Row  # Return rows as dictionaries
```

---

## 🎨 UI/Styling Configuration

### File: `static/css/style.css`

#### Change Color Scheme

**Primary Colors** (Lines 1-15):
```css
--primary-color: #6366f1;      /* Indigo */
--secondary-color: #ec4899;    /* Pink */
--success-color: #10b981;      /* Green */
--danger-color: #ef4444;       /* Red */
--warning-color: #f59e0b;      /* Orange */
--info-color: #0ea5e9;         /* Blue */
```

**Change to Warmer Colors**:
```css
--primary-color: #f97316;      /* Orange */
--secondary-color: #ef4444;    /* Red */
--success-color: #84cc16;      /* Lime */
```

#### Adjust Font Sizes

**Body Font Size** (Line ~40):
```css
body {
    font-size: 16px;  /* Default */
}
```

**Larger Font** (Better Readability):
```css
body {
    font-size: 18px;
    line-height: 1.8;
}
```

#### Change Theme

**Dark Theme** - Add to `style.css`:
```css
body {
    background: #1a1a1a;
    color: #f0f0f0;
}

.card {
    background: #2a2a2a;
    color: #f0f0f0;
}
```

---

## 🔐 Security Configuration

### Session Management

**File: `app.py` (Line 16)**

```python
app.secret_key = 'student_performance_secret_key_2024'
```

**Change to Secure Key**:
```python
import os
app.secret_key = os.environ.get('SECRET_KEY', 'dev-key-change-in-production')
```

### Password Hashing

**File: `database.py` (Line ~170)**

```python
hashed_password = generate_password_hash(password)
# Passwords are automatically hashed with Werkzeug
```

### Session Timeout

Add to `app.py`:
```python
from datetime import timedelta

app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(hours=24)
app.config['SESSION_REFRESH_EACH_REQUEST'] = True
```

---

## 📊 Feature Configuration

### Add/Remove Features for Prediction

**File: `model.py` (Lines ~150-165)**

Current features:
```python
self.feature_columns = [
    'gender', 'age', 'study_hours_per_week', 
    'attendance_rate', 'parent_education',
    'internet_access', 'extracurricular', 'previous_score'
]
```

**To Add New Feature**:
1. Update CSV dataset with new column
2. Add to feature list in `model.py`
3. Update prediction form in `predict.html`
4. Update API in `app.py`

---

## 🚀 Performance Tuning

### Increase Upload File Size Limit

**File: `app.py` (Add after Flask initialization)**:
```python
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB
```

### Cache Control

**Add to `app.py`**:
```python
from flask import make_response

@app.after_request
def set_cache_headers(response):
    response.headers['Cache-Control'] = 'public, max-age=3600'
    return response
```

### Database Connection Pooling

**File: `database.py` (Advanced)**:
```python
from sqlite3 import connection
import threading

class DatabasePool:
    def __init__(self, db_path, pool_size=5):
        self.pool = [sqlite3.connect(db_path) for _ in range(pool_size)]
```

---

## 📧 Email Configuration (Optional Future Feature)

```python
from flask_mail import Mail, Message

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'your-email@gmail.com'
app.config['MAIL_PASSWORD'] = 'your-app-password'

mail = Mail(app)
```

---

## 📊 Logging Configuration

**Add to `app.py`**:
```python
import logging

# Enable logging
logging.basicConfig(
    filename='app.log',
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)
logger.info('Application started')
```

---

## 🔄 Data Retention Policy

**File: `database.py` (Add new method)**:
```python
def delete_old_predictions(self, days=30):
    """Delete predictions older than specified days"""
    conn = self.get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        DELETE FROM predictions 
        WHERE predicted_at < datetime('now', '-' || ? || ' days')
    ''', (days,))
    
    conn.commit()
    conn.close()
```

---

## 🌐 API Configuration

### CORS Configuration (For API Access)

**Install Flask-CORS**:
```bash
pip install flask-cors
```

**File: `app.py` (Add at top)**:
```python
from flask_cors import CORS

CORS(app)  # Allow all origins
# Or specify origins:
CORS(app, origins=["http://localhost:3000"])
```

---

## 🧪 Testing Configuration

**File: `test_app.py` (Create new file)**:
```python
import unittest
from app import app

class TestApp(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True
    
    def test_home_page(self):
        response = self.app.get('/login')
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()
```

---

## 📝 Environment Variables

**Create `.env` file**:
```
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=your-secret-key-here
DATABASE_PATH=database.db
UPLOAD_FOLDER=dataset
MAX_UPLOAD_SIZE=16777216
```

**Load in `app.py`**:
```python
import os
from dotenv import load_dotenv

load_dotenv()

app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
```

---

## 🎯 Common Customizations

### 1. Change Application Title
- Edit all `.html` files: Change "Student Performance Prediction" to your title
- Edit `app.py` line 16: Update navbar text

### 2. Add Company Logo
- Replace `<i class="fas fa-graduation-cap"></i>` with `<img src="logo.png">`
- Upload logo to `static/images/` folder

### 3. Change Admin Email
- Add to `app.py`: `ADMIN_EMAIL = 'admin@example.com'`

### 4. Customize Dataset
- Replace `student_performance.csv` with your dataset
- Update feature columns in `model.py`
- Update form fields in `predict.html`

### 5. Change Model Algorithm
**File: `model.py`** - Replace RandomForestClassifier:

**Use Logistic Regression**:
```python
from sklearn.linear_model import LogisticRegression

self.model = LogisticRegression(max_iter=1000)
```

**Use Decision Tree**:
```python
from sklearn.tree import DecisionTreeClassifier

self.model = DecisionTreeClassifier(max_depth=15)
```

---

## ✅ Configuration Checklist

- [ ] Flask debug mode set appropriately
- [ ] Database path configured
- [ ] Secret key changed from default
- [ ] Upload folder specified
- [ ] ML model parameters tuned
- [ ] Color scheme customized
- [ ] Features defined correctly
- [ ] Error handling configured
- [ ] Logging enabled
- [ ] Performance optimizations applied

---

## 📚 Further Reading

- Flask Documentation: https://flask.palletsprojects.com/
- Scikit-learn: https://scikit-learn.org/
- SQLite: https://www.sqlite.org/
- Bootstrap 5: https://getbootstrap.com/
- Chart.js: https://www.chartjs.org/

---

**Configuration Complete! 🚀**
