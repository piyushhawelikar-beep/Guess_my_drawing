# Guess My Drawing (Demo AI)

A lightweight demo that lets users draw a shape on a canvas and the server attempts to "guess" the drawing using a simple image heuristic (not a trained ML model).

## How it works
- Frontend provides a HTML5 canvas to draw.
- The drawn image is sent to the Flask server as a base64 PNG.
- The server uses Pillow + NumPy and a simple heuristic (bounding-box, extent, aspect ratio) to guess the shape (circle, square, line, triangle, etc.).

## Run locally
```
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

## Notes
This is a demo AI—can be extended by integrating a trained model (e.g., quickdraw or a CNN) later.
