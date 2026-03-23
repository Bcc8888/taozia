import os
from flask import Flask, request, send_from_directory, jsonify

app = Flask(__name__)
UPLOAD = "/tmp/files"

if not os.path.exists(UPLOAD):
    os.makedirs(UPLOAD)

@app.route("/", methods=["GET", "POST", "DELETE"])
def handle():
    if request.method == "POST":
        f = request.files["file"]
        f.save(os.path.join(UPLOAD, f.filename))
        return "ok"
    if request.method == "DELETE":
        name = request.args.get("name")
        path = os.path.join(UPLOAD, name)
        if os.path.exists(path): os.remove(path)
        return "ok"
    files = os.listdir(UPLOAD)
    if request.args.get("name"):
        return send_from_directory(UPLOAD, request.args.get("name"), as_attachment=True)
    return jsonify(files)