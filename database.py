"""
Database Module for Student Performance Prediction System
Handles SQLite database operations for users, students, and predictions
"""

import sqlite3
import os
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

class Database:
    """Class to handle all database operations"""
    
    def __init__(self, db_path='database.db'):
        """Initialize database connection"""
        self.db_path = db_path
        self.init_database()
    
    def get_connection(self):
        """Get database connection"""
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row
            return conn
        except sqlite3.Error as e:
            print(f"Database connection error: {e}")
            return None
    
    def init_database(self):
        """Initialize database tables"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # Create users table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    password TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Create students table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS students (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    student_name TEXT NOT NULL,
                    gender TEXT,
                    age INTEGER,
                    study_hours_per_week REAL,
                    attendance_rate REAL,
                    parent_education TEXT,
                    internet_access TEXT,
                    extracurricular TEXT,
                    previous_score REAL,
                    final_score REAL,
                    passed TEXT,
                    uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Create predictions table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS predictions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    student_name TEXT NOT NULL,
                    gender TEXT,
                    age INTEGER,
                    study_hours_per_week REAL,
                    attendance_rate REAL,
                    parent_education TEXT,
                    internet_access TEXT,
                    extracurricular TEXT,
                    previous_score REAL,
                    prediction TEXT NOT NULL,
                    confidence REAL,
                    predicted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Create training history table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS training_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    accuracy REAL,
                    precision REAL,
                    recall REAL,
                    confusion_matrix TEXT,
                    trained_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            conn.commit()
            conn.close()
            print("Database initialized successfully")
            
        except sqlite3.Error as e:
            print(f"Error initializing database: {e}")
    
    # ==================== USER OPERATIONS ====================
    
    def register_user(self, username, email, password):
        """Register a new user"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # Hash password
            hashed_password = generate_password_hash(password)
            
            cursor.execute('''
                INSERT INTO users (username, email, password)
                VALUES (?, ?, ?)
            ''', (username, email, hashed_password))
            
            conn.commit()
            conn.close()
            return {'success': True, 'message': 'User registered successfully'}
        
        except sqlite3.IntegrityError:
            return {'success': False, 'message': 'Username or email already exists'}
        except sqlite3.Error as e:
            return {'success': False, 'message': f'Database error: {e}'}
    
    def login_user(self, username, password):
        """Authenticate user"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('SELECT id, username, password FROM users WHERE username = ?', (username,))
            user = cursor.fetchone()
            conn.close()
            
            if user and check_password_hash(user['password'], password):
                return {
                    'success': True,
                    'user_id': user['id'],
                    'username': user['username'],
                    'message': 'Login successful'
                }
            else:
                return {'success': False, 'message': 'Invalid username or password'}
        
        except sqlite3.Error as e:
            return {'success': False, 'message': f'Database error: {e}'}
    
    def get_user(self, user_id):
        """Get user by ID"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('SELECT id, username, email, created_at FROM users WHERE id = ?', (user_id,))
            user = cursor.fetchone()
            conn.close()
            
            if user:
                return dict(user)
            return None
        
        except sqlite3.Error as e:
            print(f"Error getting user: {e}")
            return None
    
    # ==================== STUDENT OPERATIONS ====================
    
    def add_students_from_csv(self, df):
        """Add students from dataframe"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            for idx, row in df.iterrows():
                cursor.execute('''
                    INSERT INTO students 
                    (student_name, gender, age, study_hours_per_week, attendance_rate,
                     parent_education, internet_access, extracurricular, previous_score, 
                     final_score, passed)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    f"Student_{idx}",
                    row.get('gender', ''),
                    row.get('age', 0),
                    row.get('study_hours_per_week', 0),
                    row.get('attendance_rate', 0),
                    row.get('parent_education', ''),
                    row.get('internet_access', ''),
                    row.get('extracurricular', ''),
                    row.get('previous_score', 0),
                    row.get('final_score', 0),
                    row.get('passed', '')
                ))
            
            conn.commit()
            conn.close()
            return {'success': True, 'message': f'{len(df)} students added to database'}
        
        except sqlite3.Error as e:
            return {'success': False, 'message': f'Database error: {e}'}
    
    def get_all_students(self):
        """Get all students from database"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM students ORDER BY uploaded_at DESC')
            students = cursor.fetchall()
            conn.close()
            
            return [dict(s) for s in students]
        
        except sqlite3.Error as e:
            print(f"Error getting students: {e}")
            return []
    
    def get_student_stats(self):
        """Get student statistics"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # Total students
            cursor.execute('SELECT COUNT(*) as total FROM students')
            total = cursor.fetchone()['total']
            
            # Pass/Fail distribution
            cursor.execute('''
                SELECT passed, COUNT(*) as count FROM students 
                WHERE passed IS NOT NULL AND passed != ''
                GROUP BY passed
            ''')
            pass_fail = {row['passed']: row['count'] for row in cursor.fetchall()}
            
            # Average scores
            cursor.execute('''
                SELECT 
                    AVG(previous_score) as avg_previous,
                    AVG(final_score) as avg_final,
                    AVG(attendance_rate) as avg_attendance,
                    AVG(study_hours_per_week) as avg_study_hours
                FROM students
            ''')
            averages = dict(cursor.fetchone())
            
            conn.close()
            
            return {
                'total_students': total,
                'pass_fail_distribution': pass_fail,
                'averages': averages
            }
        
        except sqlite3.Error as e:
            print(f"Error getting student stats: {e}")
            return {}
    
    # ==================== PREDICTION OPERATIONS ====================
    
    def add_prediction(self, prediction_data):
        """Add a new prediction"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO predictions 
                (student_name, gender, age, study_hours_per_week, attendance_rate,
                 parent_education, internet_access, extracurricular, previous_score,
                 prediction, confidence)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                prediction_data.get('student_name', 'Unknown'),
                prediction_data.get('gender', ''),
                prediction_data.get('age', 0),
                prediction_data.get('study_hours_per_week', 0),
                prediction_data.get('attendance_rate', 0),
                prediction_data.get('parent_education', ''),
                prediction_data.get('internet_access', ''),
                prediction_data.get('extracurricular', ''),
                prediction_data.get('previous_score', 0),
                prediction_data.get('prediction', ''),
                prediction_data.get('confidence', 0)
            ))
            
            conn.commit()
            conn.close()
            return {'success': True, 'message': 'Prediction saved'}
        
        except sqlite3.Error as e:
            return {'success': False, 'message': f'Database error: {e}'}
    
    def get_all_predictions(self):
        """Get all predictions"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM predictions ORDER BY predicted_at DESC')
            predictions = cursor.fetchall()
            conn.close()
            
            return [dict(p) for p in predictions]
        
        except sqlite3.Error as e:
            print(f"Error getting predictions: {e}")
            return []
    
    def get_prediction_stats(self):
        """Get prediction statistics"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # Total predictions
            cursor.execute('SELECT COUNT(*) as total FROM predictions')
            total = cursor.fetchone()['total']
            
            # Pass/Fail predictions
            cursor.execute('''
                SELECT prediction, COUNT(*) as count FROM predictions
                GROUP BY prediction
            ''')
            pred_dist = {row['prediction']: row['count'] for row in cursor.fetchall()}
            
            # Average confidence
            cursor.execute('SELECT AVG(confidence) as avg_confidence FROM predictions')
            avg_conf = cursor.fetchone()['avg_confidence']
            
            conn.close()
            
            return {
                'total_predictions': total,
                'prediction_distribution': pred_dist,
                'average_confidence': avg_conf
            }
        
        except sqlite3.Error as e:
            print(f"Error getting prediction stats: {e}")
            return {}
    
    # ==================== TRAINING HISTORY OPERATIONS ====================
    
    def save_training_history(self, training_data):
        """Save training history"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            import json
            confusion_matrix_str = json.dumps(training_data.get('confusion_matrix', []))
            
            cursor.execute('''
                INSERT INTO training_history (accuracy, precision, recall, confusion_matrix)
                VALUES (?, ?, ?, ?)
            ''', (
                training_data.get('accuracy', 0),
                training_data.get('precision', 0),
                training_data.get('recall', 0),
                confusion_matrix_str
            ))
            
            conn.commit()
            conn.close()
            return {'success': True, 'message': 'Training history saved'}
        
        except sqlite3.Error as e:
            return {'success': False, 'message': f'Database error: {e}'}
    
    def get_latest_training_history(self):
        """Get latest training history"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM training_history ORDER BY trained_at DESC LIMIT 1')
            history = cursor.fetchone()
            conn.close()
            
            if history:
                import json
                history_dict = dict(history)
                history_dict['confusion_matrix'] = json.loads(history_dict['confusion_matrix'])
                return history_dict
            return None
        
        except sqlite3.Error as e:
            print(f"Error getting training history: {e}")
            return None
    
    # ==================== UTILITY OPERATIONS ====================
    
    def clear_all_data(self):
        """Clear all data from database"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('DELETE FROM students')
            cursor.execute('DELETE FROM predictions')
            
            conn.commit()
            conn.close()
            return {'success': True, 'message': 'All data cleared'}
        
        except sqlite3.Error as e:
            return {'success': False, 'message': f'Database error: {e}'}
