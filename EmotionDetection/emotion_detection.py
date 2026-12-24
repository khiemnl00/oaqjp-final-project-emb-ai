"""Analyze emotion with the Watson NLP service in IBM Skills Network."""
import os
import requests

URL = os.getenv("WATSON_URL", "https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict")
LABELS = ("anger", "disgust", "fear", "joy", "sadness")


def emotion_detector(text_to_analyze):
    """Return five scores and the label with the highest score."""
    empty = dict.fromkeys((*LABELS, "dominant_emotion"))
    if not text_to_analyze or not text_to_analyze.strip():
        return empty
    response = requests.post(
        URL, headers={"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"},
        json={"raw_document": {"text": text_to_analyze}}, timeout=15)
    if response.status_code == 400:
        return empty
    response.raise_for_status()
    data = response.json()["emotionPredictions"][0]["emotion"]
    scores = {label: data[label] for label in LABELS}
    return {**scores, "dominant_emotion": max(scores, key=scores.get)}
