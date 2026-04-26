from flask import Flask, request, jsonify

app = Flask(__name__)

notes = []

@app.route("/api/notes", methods=["GET"])
def get_notes():
    return jsonify(notes)

@app.route("/api/notes", methods=["POST"])
def add_note():
    data = request.json
    notes.append(data["note"])
    return {"message": "Note added"}

@app.route("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)