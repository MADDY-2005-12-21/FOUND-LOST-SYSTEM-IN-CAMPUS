# 🔍 Campus Lost and Found System

A web application for reporting and browsing lost and found items on a college campus, built with Flask, SQLite and plain JavaScript.

## 🚀 Features

- User registration and login, with hashed passwords
- Report a lost or found item with name, description, location and optional image
- Browse all reported items
- Delete item reports
- Duplicate check: a new report is blocked if its title contains, or is contained in, an existing title

## 🛠️ Tech Stack

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python, Flask, Flask-CORS
- **Database:** SQLite (images are stored as Base64 text)

## 📂 Project Structure

```text
FOUND LOST SYSTEM IN CAMPUS/
├── backend/
│   └── app.py          # API and database setup
└── frontend/
    ├── index.html      # Report items
    ├── view.html       # Browse items
    ├── login.html
    ├── register.html
    ├── style.css
    └── *.js            # Page logic
```

## ▶️ Getting Started

**Requirement:** Python 3

```bash
git clone https://github.com/MADDY-2005-12-21/FOUND-LOST-SYSTEM-IN-CAMPUS.git
cd "FOUND-LOST-SYSTEM-IN-CAMPUS/FOUND LOST SYSTEM IN CAMPUS/backend"
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install flask flask-cors
python app.py
```

The backend runs at `http://127.0.0.1:5000`. Then open `frontend/register.html` in your browser to create an account.

On macOS, AirPlay Receiver can occupy port 5000. Turn it off if the server does not start.

## 🔗 API

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/register` | Create an account |
| POST | `/api/login` | Log in |
| GET | `/api/items` | List items |
| POST | `/api/items` | Add an item |
| DELETE | `/api/items/<id>` | Delete an item |

## ⚠️ Current Limitations

This is a learning project intended to run locally.

- The API has no server-side authentication
- User input is not sanitised before display

## 🔮 Planned Improvements

- Session-based authentication and owner-only deletion
- Input sanitisation
- Matching between lost and found reports

## 👤 Author

**Madhavan V**, B.Tech AI & Data Science
