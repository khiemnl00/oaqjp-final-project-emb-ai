"""Serve the Emotion Detector user interface and API."""
from flask import Flask, render_template, request
from requests import RequestException
from EmotionDetection import emotion_detector

app = Flask(__name__)


@app.route("/")
def render_index_page():
    """Display the text entry form."""
    return render_template("index.html")


@app.route("/emotionDetector")
def emotion_detector_route():
    """Format Watson scores for the browser."""
    try:
        result = emotion_detector(request.args.get("textToAnalyze", ""))
    except (RequestException, ValueError, KeyError, IndexError, TypeError):
        return "Emotion service unavailable. Please try again.", 502
    dominant = result["dominant_emotion"]
    if dominant is None:
        return "Invalid text! Please try again!"
    return (f"For the given statement, the system response is 'anger': {result['anger']}, "
            f"'disgust': {result['disgust']}, 'fear': {result['fear']}, "
            f"'joy': {result['joy']} and 'sadness': {result['sadness']}. "
            f"The dominant emotion is {dominant}.")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
