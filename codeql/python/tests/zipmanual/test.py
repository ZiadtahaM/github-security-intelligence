import os, zipfile
from flask import Flask, request
app = Flask(__name__)

@app.route("/u", methods=["POST"])
def manual(dest):
    f = request.files["a"]
    with zipfile.ZipFile(f.stream) as z:
        for name in z.namelist():
            target = os.path.join(dest, name)      # flagged: manual extraction
            with open(target, "wb") as out:        # flagged: open on built path
                out.write(z.read(name))
    return "ok"

def safe_extractall(path, dest):
    with zipfile.ZipFile(path) as z:
        z.extractall(dest)                          # NOT flagged: stdlib sanitizes
