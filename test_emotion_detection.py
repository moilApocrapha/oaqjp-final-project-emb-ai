import unittest

import EmotionDetection.emotion_detection as edetect

class TestEmotionDetector(unittest.TestCase):

    TEST_STATEMENTS = {"joy": "I am glad this happened",
            "anger" : "I am really mad about this",
            "disgust": "I feel disgusted just hearing about this",
            "sadness": "I am so sad about this",
            "fear": "I am really afraid that this will happen"}

    def test_joy(self):
        emotion = "joy"
        res = edetect.emotion_detector(self.TEST_STATEMENTS[emotion])
        self.assertEqual(res['dominant_emotion'], emotion)

    def test_anger(self):
        emotion = "anger"
        res = edetect.emotion_detector(self.TEST_STATEMENTS[emotion])
        self.assertEqual(res['dominant_emotion'], emotion)
    
    def test_disgust(self):
        emotion = "disgust"
        res = edetect.emotion_detector(self.TEST_STATEMENTS[emotion])
        self.assertEqual(res['dominant_emotion'], emotion)

    def test_sadness(self):
        emotion = "sadness"
        res = edetect.emotion_detector(self.TEST_STATEMENTS[emotion])
        self.assertEqual(res['dominant_emotion'], emotion)

    def test_fear(self):
        emotion = "fear"
        res = edetect.emotion_detector(self.TEST_STATEMENTS[emotion])
        self.assertEqual(res['dominant_emotion'], emotion)

if __name__ == '__main__':
    unittest.main()

