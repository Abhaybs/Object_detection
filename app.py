from flask import Flask, Response, render_template, request
import os
import json
from utils.detector import model
import cv2
from utils.detector import detect_image
from utils.detector import detect_video
from werkzeug.utils import secure_filename
app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
RESULT_FOLDER = "static/results"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
video_path = None

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)


@app.route("/")
def home():

    return render_template("index.html")


@app.route("/detect", methods=["POST"])
def detect():

    file = request.files["image"]

    filename = secure_filename(file.filename)

    path = os.path.join(UPLOAD_FOLDER, filename)

    file.save(path)

    result, objects, confidence = detect_image(path)

    count = {}

    for obj in objects:

        count[obj] = count.get(obj, 0) + 1

    return render_template(

        "result.html",

        result=result,

        objects=objects,

        confidence=confidence,

        count=count

    )


@app.route("/history")
def history():

    try:

        with open("history/history.json") as f:

            data = json.load(f)

    except:

        data = {}

    return render_template("history.html", data=data)


@app.route("/webcam")
def webcam():

    os.system("python webcam.py")

    return render_template("webcam.html")
@app.route("/detect_video", methods=["POST"])

def detect_video_route():

    file = request.files.get("video")

    if file is None or file.filename == "":
        return render_template("index.html")

    filename = secure_filename(file.filename)

    path = os.path.join(UPLOAD_FOLDER, filename)

    file.save(path)

    result = detect_video(path)

    return render_template("video_result.html",
                           video=result)
def generate_frames():

    global video_path

    if not video_path or not os.path.exists(video_path):
        return

    cap = cv2.VideoCapture(video_path)

    while True:

        success, frame = cap.read()

        if not success:
            break

        results = model(frame)

        frame = results[0].plot()

        ret, buffer = cv2.imencode('.jpg', frame)

        frame = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n'
               + frame + b'\r\n')
@app.route('/video_feed')

def video_feed():

    return Response(generate_frames(),

                    mimetype='multipart/x-mixed-replace; boundary=frame')
@app.route("/upload_video", methods=["POST"])

def upload_video():

    global video_path

    file = request.files.get("video")

    if file is None or file.filename == "":
        return render_template("index.html")

    filename = secure_filename(file.filename)

    video_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)

    file.save(video_path)

    return render_template("video_live.html")
app.run(debug=True)
