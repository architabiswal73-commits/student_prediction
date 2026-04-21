# 🚀 START HERE - QUICK SETUP GUIDE

## Student Performance Prediction System

**Everything is ready!** Follow these 6 simple steps to run the application.

---

## ⚡ QUICK START (5 Minutes)

### **Step 1: Open Terminal/Command Prompt**
Press `Win + R`, type `cmd`, hit Enter

### **Step 2: Navigate to Project**
```bash
cd c:\Users\archi\OneDrive\Documents\student_prediction\app_project
```

### **Step 3: Create Virtual Environment**
```bash
python -m venv venv
```
(Takes 10-20 seconds)

### **Step 4: Activate Virtual Environment**
```bash
venv\Scripts\activate
```
(You'll see `(venv)` at the start of the command line)

### **Step 5: Install Dependencies**
```bash
pip install -r requirements.txt
```
(Takes 1-2 minutes)

### **Step 6: Run Application**
```bash
python app.py
```
(You'll see: "WARNING in app.run(), use app.run_server()" - This is normal!)

### **Step 7: Open in Browser**
👉 **Visit:** http://127.0.0.1:5000

---

## ✅ YOU'RE RUNNING!

You should see a login page. Now:

1. **Register** - Create account (username & password)
2. **Upload** - Upload the CSV from dataset/student_performance.csv
3. **Train** - Click "Start Training" to train the ML model
4. **Predict** - Fill in student details and get predictions
5. **Analyze** - View charts and statistics

---

## 📁 WHAT YOU HAVE

```
✅ 3 Python files (Backend)
✅ 11 HTML templates (Frontend)
✅ 1 CSS file (Styling)
✅ 1 JavaScript file (Interactivity)
✅ 1 Dataset (student_performance.csv)
✅ 4 Documentation files
✅ 100% Ready to run
```

---

## 📚 DOCUMENTATION FILES

| File | What to Read | Time |
|------|-------------|------|
| **QUICK_START.md** | Setup & usage | 5 min |
| **README.md** | Complete documentation | 15 min |
| **CONFIGURATION.md** | How to customize | 10 min |
| **PROJECT_SUMMARY.md** | What was built | 10 min |

---

## 🎯 WORKFLOW INSIDE THE APP

1. **Register**
   - Create username & password
   - Click "Register"
   - Login with credentials

2. **Upload Data**
   - Go to "Upload Data"
   - Select `dataset/student_performance.csv`
   - Click "Upload CSV"
   - See statistics

3. **Train Model**
   - Go to "Train Model"
   - Click "Start Training"
   - Wait 2-5 minutes
   - See accuracy metrics

4. **Make Predictions**
   - Go to "Predict"
   - Fill in student details
   - Click "Predict"
   - See Pass/Fail result

5. **View Analytics**
   - Go to "Visualizations"
   - See charts & graphs

6. **Check History**
   - Go to "Prediction History"
   - See all predictions made
   - Export as CSV report

---

## 🎨 FEATURES INCLUDED

✅ **User Authentication** - Secure login/registration  
✅ **Data Upload** - Upload CSV files  
✅ **ML Training** - Train Random Forest model  
✅ **Predictions** - Real-time student predictions  
✅ **Visualizations** - Interactive charts  
✅ **Reports** - Export data as CSV  
✅ **History** - Track all predictions  
✅ **Dashboard** - System overview  

---

## 🛠️ TROUBLESHOOTING

### **Port 5000 Already in Use?**
Edit line 199 in `app.py`:
```python
app.run(debug=True, host='127.0.0.1', port=5001)  # Change to 5001
```
Then visit http://127.0.0.1:5001

### **Python Not Found?**
Install Python from python.org or use:
```bash
python --version
```

### **pip Not Found?**
Try:
```bash
python -m pip install -r requirements.txt
```

### **Virtual Environment Issues?**
Delete `venv` folder and repeat:
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### **Database Error?**
Delete `database.db` file (it will be recreated)

### **Model Not Found?**
Train the model first by clicking "Start Training"

---

## 🔧 CUSTOMIZATION

### Change Port (default: 5000)
Edit `app.py` line 199:
```python
app.run(debug=True, host='127.0.0.1', port=YOUR_PORT)
```

### Change UI Colors
Edit `static/css/style.css` lines 1-15:
```css
--primary: #6366f1;      /* Change primary color */
--secondary: #ec4899;    /* Change secondary color */
```

### Tune ML Model
Edit `model.py` around line 90:
```python
RandomForestClassifier(n_estimators=100, max_depth=15, min_samples_split=5)
```

---

## 📊 FILE LOCATIONS

| What | Location |
|------|----------|
| Main App | `app.py` |
| ML Model | `model.py` |
| Database | `database.py` |
| HTML Pages | `templates/` |
| Styling | `static/css/style.css` |
| JavaScript | `static/js/script.js` |
| Dataset | `dataset/student_performance.csv` |
| Documentation | `README.md`, `QUICK_START.md`, etc. |

---

## 💡 TIPS

✅ **First Time?** Read QUICK_START.md (takes 5 min)  
✅ **Need Help?** Check README.md troubleshooting section  
✅ **Want to Customize?** Read CONFIGURATION.md  
✅ **Want to Learn?** Read the comments in the code!  
✅ **Keep it Running?** Don't close the terminal window  

---

## ⏸️ STOPPING THE APPLICATION

1. Go to the terminal window running the app
2. Press `Ctrl + C`
3. The application will stop
4. Terminal will return to normal

---

## 🚀 YOU'RE ALL SET!

**Just copy and paste these commands:**

```bash
cd c:\Users\archi\OneDrive\Documents\student_prediction\app_project
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Then open: **http://127.0.0.1:5000**

---

## 📞 NEED HELP?

1. **Setup Issues** → Read QUICK_START.md
2. **Features** → Read README.md
3. **Customization** → Read CONFIGURATION.md
4. **How it Works** → Read PROJECT_SUMMARY.md
5. **Code Help** → Check comments in Python files

---

## ✨ HAVE FUN!

Your complete ML web application is ready to explore.

Register, upload data, train the model, and make predictions!

**Happy Learning! 🎓🔮**

---

**Questions?** Everything is documented. Just read the README files!
