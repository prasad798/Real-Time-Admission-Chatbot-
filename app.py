
from flask import Flask, request, jsonify, render_template, session, redirect, url_for
import csv, os

app = Flask(__name__)
app.secret_key = "dev_secret_key"

USERS = {
    "admin": "123",
    "student1": "password123"
}

# ========================
# Load chatbot responses from CSV
# ========================
RESPONSES = {}
csv_file = os.path.join("data", "Book.csv")


if os.path.exists(csv_file):
    with open(csv_file, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            # ✅ Only add if correct headers exist
            if "keyword" in row and "response" in row:
                key = row["keyword"].strip().lower()
                RESPONSES[key] = row["response"].strip()

print("✅ Loaded responses:", RESPONSES)  # Debug print


# ========================
# ROUTES
# ========================

@app.route("/")
def home():
    return render_template("login.html")


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    if username in USERS and USERS[username] == password:
        session["user"] = username
        return jsonify(ok=True, next="/chat")
    return jsonify(ok=False, error="Invalid credentials"), 401


@app.route("/chat")
def chat():
    if "user" not in session:
        return redirect(url_for("home"))  # ✅ protect chat page
    return render_template("chat.html")


@app.route("/logout")
def logout():
    session.pop("user", None)  # ✅ clear session
    return redirect(url_for("home"))  # ✅ back to login page


@app.route("/api/chat", methods=["POST"])
def api_chat():
    data = request.get_json()
    message = data.get("message", "").strip().lower()

    # ✅ First: exact match
    if message in RESPONSES:
        print(f"Matched EXACT: {message} -> {RESPONSES[message]}")
        return jsonify(ok=True, response=RESPONSES[message])

    # ✅ Second: partial match (keyword inside message)
    for keyword, reply in RESPONSES.items():
        if keyword in message:
            print(f"Matched PARTIAL: {keyword} in {message} -> {reply}")
            return jsonify(ok=True, response=reply)

    # ✅ Fallback if nothing matched
    print(f"No match for: {message}")
    return jsonify(ok=True, response=f"You said: {message}")


# ========================
# MAIN
# ========================
if __name__ == "__main__":
    app.run(debug=True)
