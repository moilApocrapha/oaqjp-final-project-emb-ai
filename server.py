"""
Executing this module initiates the application of emotion
detection. Flask is used to serve content on localhost:5000.
"""

from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Dectector")

@app.route("/")
def index_page():
    """The application route to the index page resource."""
    return render_template("index.html")

@app.route("/emotionDetector")
def emotion_analyzer():
    """The application route that executes emotion analysis."""
    tta = request.args.get("textToAnalyze")
    response = emotion_detector(tta)

    msg = ["For the given statement, the system response is ",
        f"'anger':{response.get('anger')}, ",
        f"'disgust':{response.get('disgust')}, ",
        f"'fear':{response.get('fear')}, ",
        f"'joy':{response.get('joy')} and ",
        f"'sadness':{response.get('sadness')}. ",
        f"The dominant emotion is <b>{response.get('dominant_emotion')}</b>."]

    return "".join(msg)


if __name__ == "__main__":
    app.run(host="0.0.0.0",  port=5000)
