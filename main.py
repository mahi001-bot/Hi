from flask import Flask, render_template, redirect, url_for, jsonify

app = Flask(__name__)
app.secret_key = "11"  # 🔑 Key 11

# Fake conversations storage
MESSAGES = [
    {"user": "Zoya", "text": "Mission report uploaded ✅"},
    {"user": "HQ", "text": "Proceed with Operation Falcon."},
    {"user": "Zoya", "text": "Copy that. Engaging..."}
]

@app.route("/")
def home():
    return render_template("dashboard.html")

@app.route("/logout")
def logout():
    return redirect(url_for("home"))

@app.route("/msgssender")
def msgssender():
    return "<h1>Message Sender Tool</h1><p>Here you will implement bulk messaging.</p>"

@app.route("/cmntsender")
def cmntsender():
    return "<h1>Comment Sender Tool</h1><p>Here you will implement comment automation.</p>"

# ✅ New Convo Inbox route
@app.route("/inbox")
def inbox():
    return render_template("inbox.html")

# ✅ API endpoint to fetch messages (for loader)
@app.route("/api/messages")
def get_messages():
    return jsonify(MESSAGES)

if __name__ == "__main__":
    app.run(debug=True)￼Enter
