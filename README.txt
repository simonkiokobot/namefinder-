# Name Finder Pro — Flask App
### By Huncho Networks

---

## FOLDER STRUCTURE
```
namefinder/
├── app.py              ← Flask backend
├── requirements.txt    ← Python packages
├── Procfile            ← For free hosting
├── templates/
│   └── index.html      ← Frontend UI
├── uploads/            ← Temp uploaded files
└── results/            ← Temp result files
```

---

## RUN ON YOUR PC (LOCAL)

### Step 1 — Install Python
Download from https://python.org (Python 3.10+)

### Step 2 — Open Command Prompt in the namefinder folder
```
cd namefinder
```

### Step 3 — Install requirements
```
pip install -r requirements.txt
```

### Step 4 — Run the app
```
python app.py
```

### Step 5 — Open in browser
```
http://localhost:5000
```

---

## FREE ONLINE HOSTING OPTIONS

### OPTION 1 — Render.com (RECOMMENDED — Free tier)
1. Go to https://render.com and sign up free
2. Click "New" → "Web Service"
3. Connect your GitHub account
4. Upload this folder to a GitHub repo
5. Select the repo in Render
6. Set:
   - Build Command: pip install -r requirements.txt
   - Start Command: gunicorn app:app
7. Click "Create Web Service"
8. Your app is live at: https://yourappname.onrender.com

### OPTION 2 — Railway.app (Free tier)
1. Go to https://railway.app and sign up
2. Click "New Project" → "Deploy from GitHub"
3. Upload folder to GitHub first
4. Railway auto-detects Flask and deploys
5. Live in 2 minutes

### OPTION 3 — PythonAnywhere (Free tier)
1. Go to https://pythonanywhere.com
2. Sign up for free
3. Go to "Files" → upload all files
4. Go to "Web" → Add new web app → Flask
5. Set source code path to your folder
6. Click Reload
7. Live at: yourusername.pythonanywhere.com

### OPTION 4 — Connect to Your Existing Huncho Server
If your Flask server is already running:
1. Copy the namefinder folder to your server
2. Run: gunicorn app:app --bind 0.0.0.0:5001
3. Add Nginx route:
   location /finder {
       proxy_pass http://127.0.0.1:5001;
   }

---

## UPLOAD TO GITHUB (needed for Render/Railway)

1. Go to https://github.com and create a free account
2. Click "New Repository" → name it "namefinder"
3. Upload all files from this folder
4. Connect to Render or Railway

---

## NOTES
- Handles files of ANY size (streams line by line)
- Results auto-saved as .txt for download
- Works on PC, mobile browser, tablet
