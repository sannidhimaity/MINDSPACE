# 🌸 MindBloom — Mental Health & Emotion Tracker

A beautiful, full-featured mental wellness app built with Streamlit and the blue ocean color palette.

---

## 🚀 STEP-BY-STEP SETUP GUIDE

### Step 1: Install Python
Make sure you have **Python 3.9+** installed.
Download from: https://www.python.org/downloads/

Check: `python --version`

---

### Step 2: Create Your Project Folder
```bash
mkdir mindbloom
cd mindbloom
```

Then copy these files into the folder:
- `app.py`
- `requirements.txt`
- `.streamlit/config.toml`  (create .streamlit folder first)

---

### Step 3: Create a Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac / Linux
python3 -m venv venv
source venv/bin/activate
```

---

### Step 4: Install Dependencies
```bash
pip install -r requirements.txt
```

---

### Step 5: Run the App
```bash
streamlit run app.py
```

The app will open in your browser at: **http://localhost:8501**

---

## 📁 File Structure
```
mindbloom/
├── app.py                  ← Main app (all pages inside)
├── requirements.txt        ← Python packages
├── Procfile               ← For Heroku/Railway deployment
├── data/
│   └── app_data.json      ← Auto-created when you use the app
└── .streamlit/
    └── config.toml        ← Theme & server config
```

---

## 🤖 AI Therapist Setup (Optional)
To use the AI Therapist with GPT-4:
1. Get an API key from https://platform.openai.com
2. In the app, go to **AI Therapist** tab
3. Paste your `sk-...` key into the input field
4. Start chatting!

**Note:** The therapist works WITHOUT an API key too — it uses built-in empathetic responses.

---

## ☁️ DEPLOY TO THE CLOUD

### Option A: Streamlit Community Cloud (FREE & Easiest)
1. Push your code to GitHub
2. Go to https://share.streamlit.io
3. Click "New app" → connect your GitHub repo
4. Set main file path: `app.py`
5. Click "Deploy"!

### Option B: Railway.app
1. Push to GitHub
2. Go to https://railway.app
3. "New Project" → "Deploy from GitHub repo"
4. It auto-detects the Procfile

### Option C: Heroku
```bash
heroku create your-mindbloom-app
git push heroku main
```

---

## ✨ App Features

| Page | Features |
|------|----------|
| 🔑 Login/Register | Beautiful tabbed auth UI |
| 🏠 Home | Greeting, quick stats, daily quote |
| 😊 Mood Check-in | 8 mood options with visual selection |
| ✅ Daily Tasks | Mood-based + custom tasks, celebration effects |
| 📊 Progress | Weekly bar chart + monthly trend + mood pie chart |
| 📖 Journal | Daily prompts, rich text, past entries |
| 🤖 AI Therapist | GPT-4 or offline empathetic responses |

---

## 🎨 Color Palette Used
- `#021024` — Deep navy (background)
- `#052659` — Dark blue (cards)
- `#5483B3` — Mid blue (accents)
- `#7DA0CA` — Light blue (secondary text)
- `#C1E8FF` — Ice blue (text)

---

## 🛠️ Common Issues

**"Module not found"** → Run `pip install -r requirements.txt` again

**"Port already in use"** → Run `streamlit run app.py --server.port=8502`

**Data not saving** → Make sure `data/` folder can be created in your directory

---

Made with 💙 for your mental wellness journey
