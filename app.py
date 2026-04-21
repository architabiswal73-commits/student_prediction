"""
Student Performance Prediction System - Flask Web Application
Main application file with all routes and logic
"""

from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from functools import wraps
import os
import pandas as pd
import json
from datetime import datetime
from database import Database
from model import StudentPerformanceModel

# Initialize Flask app
app = Flask(__name__)
app.secret_key = 'student_performance_secret_key_2024'
app.config['UPLOAD_FOLDER'] = 'dataset'

# Initialize database and model
db = Database('database.db')
ml_model = StudentPerformanceModel('models/model.pkl')

# Create necessary directories
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs('models', exist_ok=True)

# ==================== DECORATORS ====================

def login_required(f):
    """Decorator to check if user is logged in"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# ==================== UTILITY FUNCTIONS ====================

def get_dataset_stats():
    """Get statistics from the uploaded dataset"""
    stats = {
        'students': db.get_student_stats(),
        'predictions': db.get_prediction_stats()
    }
    return stats

# ==================== ROUTES - AUTHENTICATION ====================

@app.route('/', methods=['GET'])
def index():
    """Home page"""
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration page"""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        
        # Validation
        if not username or len(username) < 3:
            return render_template('register.html', 
                                 error='Username must be at least 3 characters')
        
        if not email or '@' not in email:
            return render_template('register.html', error='Invalid email address')
        
        if not password or len(password) < 6:
            return render_template('register.html', 
                                 error='Password must be at least 6 characters')
        
        if password != confirm_password:
            return render_template('register.html', error='Passwords do not match')
        
        # Register user
        result = db.register_user(username, email, password)
        
        if result['success']:
            return render_template('register.html', 
                                 success='Registration successful. Please login.')
        else:
            return render_template('register.html', error=result['message'])
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login page"""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        
        if not username or not password:
            return render_template('login.html', error='Username and password required')
        
        result = db.login_user(username, password)
        
        if result['success']:
            session['user_id'] = result['user_id']
            session['username'] = result['username']
            return redirect(url_for('dashboard'))
        else:
            return render_template('login.html', error=result['message'])
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    """User logout"""
    session.clear()
    return redirect(url_for('login'))

# ==================== ROUTES - MAIN PAGES ====================

@app.route('/dashboard')
@login_required
def dashboard():
    """Dashboard page with system overview"""
    stats = get_dataset_stats()
    training_stats = ml_model.get_training_stats()
    
    return render_template('dashboard.html',
                         username=session.get('username'),
                         stats=stats,
                         training_stats=training_stats)

@app.route('/upload')
@login_required
def upload_page():
    """Data upload page"""
    return render_template('upload.html', username=session.get('username'))

@app.route('/train')
@login_required
def train_page():
    """Model training page"""
    training_stats = ml_model.get_training_stats()
    return render_template('train.html',
                         username=session.get('username'),
                         training_stats=training_stats)

@app.route('/predict')
@login_required
def predict_page():
    """Student prediction page"""
    model_trained = ml_model.model is not None
    return render_template('predict.html',
                         username=session.get('username'),
                         model_trained=model_trained)

@app.route('/visualize')
@login_required
def visualize_page():
    """Data visualization page"""
    stats = get_dataset_stats()
    training_stats = ml_model.get_training_stats()
    feature_importance = ml_model.get_feature_importance()
    
    return render_template('visualize.html',
                         username=session.get('username'),
                         stats=stats,
                         training_stats=training_stats,
                         feature_importance=feature_importance)

@app.route('/history')
@login_required
def history_page():
    """Prediction history page"""
    predictions = db.get_all_predictions()
    return render_template('history.html',
                         username=session.get('username'),
                         predictions=predictions)

# ==================== ROUTES - API ENDPOINTS ====================

@app.route('/api/upload-csv', methods=['POST'])
@login_required
def upload_csv():
    """Handle CSV file upload"""
    try:
        if 'file' not in request.files:
            return jsonify({'success': False, 'message': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'success': False, 'message': 'No file selected'}), 400
        
        if not file.filename.endswith('.csv'):
            return jsonify({'success': False, 'message': 'Only CSV files are allowed'}), 400
        
        # Save file
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], 'uploaded_data.csv')
        file.save(filepath)
        
        # Load and validate data
        df = pd.read_csv(filepath)
        
        if df.empty:
            return jsonify({'success': False, 'message': 'CSV file is empty'}), 400
        
        # Add to database
        db.add_students_from_csv(df)
        
        stats = db.get_student_stats()
        
        return jsonify({
            'success': True,
            'message': f'Successfully uploaded {len(df)} students',
            'stats': stats
        })
    
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error: {str(e)}'}), 500

@app.route('/api/train-model', methods=['POST'])
@login_required
def train_model():
    """Train the ML model"""
    try:
        csv_path = os.path.join(app.config['UPLOAD_FOLDER'], 'student_performance.csv')
        
        if not os.path.exists(csv_path):
            return jsonify({
                'success': False,
                'message': 'Dataset not found. Please ensure student_performance.csv is in the dataset folder.'
            }), 400
        
        # Train model
        training_stats = ml_model.train_model(csv_path)
        
        # Save to database
        db.save_training_history(training_stats)
        
        accuracy = training_stats.get('accuracy', 0)
        within_target_band = 0.80 <= accuracy <= 0.90
        possible_overfitting = accuracy > 0.90
        
        return jsonify({
            'success': True,
            'message': 'Model trained successfully',
            'training_stats': training_stats,
            'within_target_band': within_target_band,
            'possible_overfitting': possible_overfitting,
            'accuracy_percentage': f"{accuracy * 100:.2f}%"
        })
    
    except Exception as e:
        return jsonify({'success': False, 'message': f'Training error: {str(e)}'}), 500

@app.route('/api/predict', methods=['POST'])
@login_required
def predict():
    """Make a prediction"""
    try:
        if ml_model.model is None:
            return jsonify({
                'success': False,
                'message': 'Model not trained. Please train the model first.'
            }), 400
        
        data = request.get_json()
        
        # Validate input
        required_fields = [
            'student_name', 'gender', 'age', 'study_hours_per_week',
            'attendance_rate', 'parent_education', 'internet_access',
            'extracurricular', 'previous_score'
        ]
        
        if not all(field in data for field in required_fields):
            return jsonify({
                'success': False,
                'message': 'Missing required fields'
            }), 400
        
        # Prepare input for model
        input_data = {
            'gender': str(data['gender']),
            'age': int(data['age']),
            'study_hours_per_week': float(data['study_hours_per_week']),
            'attendance_rate': float(data['attendance_rate']),
            'parent_education': str(data['parent_education']),
            'internet_access': str(data['internet_access']),
            'extracurricular': str(data['extracurricular']),
            'previous_score': float(data['previous_score'])
        }
        
        # Make prediction
        prediction_result = ml_model.predict(input_data)
        
        # Prepare data for saving
        save_data = {
            'student_name': data['student_name'],
            'gender': data['gender'],
            'age': data['age'],
            'study_hours_per_week': data['study_hours_per_week'],
            'attendance_rate': data['attendance_rate'],
            'parent_education': data['parent_education'],
            'internet_access': data['internet_access'],
            'extracurricular': data['extracurricular'],
            'previous_score': data['previous_score'],
            'prediction': prediction_result['prediction'],
            'confidence': prediction_result['confidence']
        }
        
        # Save prediction to database
        db.add_prediction(save_data)
        
        return jsonify({
            'success': True,
            'prediction': prediction_result['prediction'],
            'confidence': f"{prediction_result['confidence']:.2f}%",
            'probability_pass': f"{prediction_result['probability_pass'] * 100:.2f}%",
            'probability_fail': f"{prediction_result['probability_fail'] * 100:.2f}%"
        })
    
    except Exception as e:
        return jsonify({'success': False, 'message': f'Prediction error: {str(e)}'}), 500

@app.route('/api/stats')
@login_required
def get_stats():
    """Get current statistics"""
    try:
        stats = get_dataset_stats()
        return jsonify({'success': True, 'data': stats})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/training-stats')
@login_required
def get_training_stats():
    """Get training statistics"""
    try:
        training_stats = ml_model.get_training_stats()
        feature_importance = ml_model.get_feature_importance()
        
        return jsonify({
            'success': True,
            'training_stats': training_stats,
            'feature_importance': feature_importance
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/predictions')
@login_required
def get_predictions():
    """Get all predictions"""
    try:
        predictions = db.get_all_predictions()
        return jsonify({'success': True, 'data': predictions})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/download-report')
@login_required
def download_report():
    """Download prediction report"""
    try:
        predictions = db.get_all_predictions()
        
        if not predictions:
            return jsonify({
                'success': False,
                'message': 'No predictions available'
            }), 400
        
        # Convert to DataFrame
        df = pd.DataFrame(predictions)
        
        # Create CSV content
        csv_content = df.to_csv(index=False)
        
        return jsonify({
            'success': True,
            'csv_data': csv_content,
            'filename': f"predictions_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        })
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/clear-data', methods=['POST'])
@login_required
def clear_data():
    """Clear all uploaded data"""
    try:
        result = db.clear_all_data()
        return jsonify(result)
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def page_not_found(e):
    """Handle 404 errors"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(e):
    """Handle 500 errors"""
    return render_template('500.html'), 500

# ==================== INITIALIZATION ====================

if __name__ == '__main__':
    print("=" * 60)
    print("Student Performance Prediction System")
    print("=" * 60)
    print(f"Starting Flask server...")
    print(f"Access the application at: http://127.0.0.1:5000")
    print("=" * 60)
    
    app.run(debug=True, host='127.0.0.1', port=5000)
