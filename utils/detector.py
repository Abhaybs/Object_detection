from ultralytics import YOLO
import cv2
import uuid
import json

model = YOLO("model/yolov8n.pt")

HISTORY_FILE = "history/history.json"


def save_history(filename, objects):

    data = {}

    try:
        with open(HISTORY_FILE) as f:
            data = json.load(f)
    except:
        data = {}

    data[filename] = objects

    with open(HISTORY_FILE, "w") as f:
        json.dump(data, f)


def detect_image(image_path):

    results = model(image_path)

    plotted = results[0].plot()

    filename = str(uuid.uuid4()) + ".jpg"

    save_path = "static/results/" + filename

    cv2.imwrite(save_path, plotted)

    names = results[0].names

    objects = []

    confidence = []

    for box in results[0].boxes:

        objects.append(names[int(box.cls)])
        confidence.append(float(box.conf))

    save_history(filename, objects)

    return filename, objects, confidence
def detect_video(video_path):

    cap = cv2.VideoCapture(video_path)

    filename = str(uuid.uuid4()) + ".mp4"

    output_path = "static/results/" + filename

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')

    out = cv2.VideoWriter(output_path, fourcc, 20.0,
                          (int(cap.get(3)), int(cap.get(4))))

    while cap.isOpened():

        ret, frame = cap.read()

        if not ret:
            break

        results = model(frame)

        frame = results[0].plot()

        out.write(frame)

    cap.release()

    out.release()

    return filename