from flask import Flask, render_template, request, jsonify
import os
import io
import base64
from PIL import Image, ImageOps
import numpy as np

app = Flask(__name__)

# Simple heuristic classifier: inspects the drawn image and guesses circle/rectangle/line/unknown
def classify_image(pil_img):
    # convert to grayscale and binary
    img = pil_img.convert('L')
    img = ImageOps.invert(img)
    arr = np.array(img)
    # threshold
    mask = arr > 50
    area = mask.sum()
    if area == 0:
        return "blank"
    ys, xs = np.where(mask)
    minx, maxx = xs.min(), xs.max()
    miny, maxy = ys.min(), ys.max()
    w = maxx - minx + 1
    h = maxy - miny + 1
    bbox_area = w * h
    extent = area / bbox_area if bbox_area>0 else 0
    aspect = w / h if h>0 else 1.0

    # heuristics
    if extent > 0.6 and 0.8 <= aspect <= 1.25:
        return "circle/oval"
    if extent > 0.5 and (aspect < 0.6 or aspect > 1.7):
        return "line/long shape"
    if extent > 0.45 and 0.9 <= aspect <= 1.2:
        return "square/rectangle"
    if extent < 0.45:
        return "triangle/irregular"
    return "unknown shape"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/guess', methods=['POST'])
def guess():
    data = request.json.get('image')
    if not data:
        return jsonify({'error':'no image'}), 400
    header, b64 = data.split(',',1) if ',' in data else (None,data)
    img_bytes = base64.b64decode(b64)
    buf = io.BytesIO(img_bytes)
    pil = Image.open(buf).convert('RGBA').resize((280,280))
    # classify
    guess = classify_image(pil)
    return jsonify({'guess': guess})

if __name__ == '__main__':
    app.run(debug=True)
