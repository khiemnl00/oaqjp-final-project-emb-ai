# Final project

Repository for final project — Emotion Detector using IBM Watson NLP and Flask.

Run in the Skills Network lab with access to Watson NLP.

```bash
python3 -m pip install flask requests pylint
python3 -m unittest -v test_emotion_detection
python3 -m pylint server.py
python3 server.py
```

Open port 5000 and enter an English sentence. The application displays anger, disgust, fear, joy, sadness and the dominant emotion.
