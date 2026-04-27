from flask import Flask, request, jsonify
import sqlite3
from flask_cors import CORS
from model import generate_paper
from pdf_generator import create_pdf

app = Flask(__name__)
CORS(app)

# Database init
def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()

    c.execute('''CREATE TABLE IF NOT EXISTS users
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                 username TEXT,
                 password TEXT)''')

    c.execute('''CREATE TABLE IF NOT EXISTS papers
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                 user_id INTEGER,
                 topic TEXT,
                 content TEXT)''')

    conn.commit()
    conn.close()

init_db()

# Signup
@app.route('/signup', methods=['POST'])
def signup():
    data = request.json
    conn = sqlite3.connect('database.db')
    c = conn.cursor()

    c.execute("INSERT INTO users (username, password) VALUES (?, ?)",
              (data['username'], data['password']))

    conn.commit()
    conn.close()

    return jsonify({"message": "Signup success"})

# Login
@app.route('/login', methods=['POST'])
def login():
    data = request.json
    conn = sqlite3.connect('database.db')
    c = conn.cursor()

    c.execute("SELECT * FROM users WHERE username=? AND password=?",
              (data['username'], data['password']))

    user = c.fetchone()
    conn.close()

    if user:
        return jsonify({"status": "success", "user_id": user[0]})
    else:
        return jsonify({"status": "fail"})

# Generate Paper
@app.route('/generate', methods=['POST'])
def generate():
    data = request.json
    topic = data['topic']
    user_id = data['user_id']

    paper = generate_paper(topic)

    conn = sqlite3.connect('database.db')
    c = conn.cursor()

    c.execute("INSERT INTO papers (user_id, topic, content) VALUES (?, ?, ?)",
              (user_id, topic, paper))

    conn.commit()
    conn.close()

    return jsonify({"paper": paper})

# Download PDF
@app.route('/download', methods=['POST'])
def download():
    data = request.json
    content = data['content']

    filename = create_pdf(content)

    return jsonify({"file": filename})
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Backend Working"
@app.route("/api/generate", methods=["POST"])
def generate():
    data = request.get_json()
    text = data.get("text")

    return jsonify({
        "message": "success",
        "data": f"Research Paper generated on: {text}"
    })

if __name__ == "__main__":
    app.run(debug=True)