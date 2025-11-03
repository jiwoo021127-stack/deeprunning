from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
import os
from model_utils import detect_objects

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "static/uploads"
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

ALLOWED_EXT = {"png", "jpg", "jpeg"}

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXT

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        if "image" not in request.files:
            return "파일이 없습니다."
        file = request.files["image"]
        if file.filename == "":
            return "파일 이름이 없습니다."
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            input_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
            output_path = os.path.join(app.config["UPLOAD_FOLDER"], "result_" + filename)
            file.save(input_path)
            detect_objects(input_path, output_path)
            return render_template("result.html", orig=filename, result="result_" + filename)
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
