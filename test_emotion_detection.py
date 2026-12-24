"""Run these five checks in the Watson-enabled lab."""
import unittest
from EmotionDetection import emotion_detector


class TestEmotionDetector(unittest.TestCase):
    def test_predictions(self):
        for sentence, expected in [
            ("I am glad this happened", "joy"),
            ("I am really mad about this", "anger"),
            ("I feel disgusted just hearing about this", "disgust"),
            ("I am so sad about this", "sadness"),
            ("I am really afraid that this will happen", "fear"),
        ]:
            with self.subTest(sentence=sentence):
                self.assertEqual(emotion_detector(sentence)["dominant_emotion"], expected)


if __name__ == "__main__":
    unittest.main()
