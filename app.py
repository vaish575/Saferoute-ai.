from flask import Flask, send_from_directory

app = Flask(__name__)

# Serves your Welcome Page (Screen 1) by default
@app.route("/")
def home():
    return send_from_directory(".", "index.html")

# Serves your CSS and all other HTML screens (login, dashboard, journey, safety)
@app.route("/<path:filename>")
def serve_files(filename):
    return send_from_directory(".", filename)

if __name__ == "__main__":
    print("🛡️ SafeRoute AI Python Server Running! Open http://127.0.0.1:5000")
    app.run(debug=True)