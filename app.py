from flask import Flask, render_template, request
import os
from detector import detect_vehicles

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# ---------- MAIN APP (AI TOOL) ----------
@app.route("/", methods=["GET", "POST"])
def index():
    results = []
    image_path = None

    if request.method == "POST":
        file = request.files["image"]
        if file:
            image_path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
            file.save(image_path)
            results = detect_vehicles(image_path)

    return render_template("index.html", results=results, image=image_path)


# ---------- LANDING PAGE ----------
@app.route("/landing")
def landing():
    return render_template("landing.html")


if __name__ == "__main__":
    app.run(debug=True)


