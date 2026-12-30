import requests
import json

def emotion_detector(text_to_analyze):
    # Request Template
    URL = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    HEADER = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    INPUT = { "raw_document": { "text": text_to_analyze } }

    response = requests.post(URL, json=INPUT, headers=HEADER)
    if response.status_code == 400:
        return {'anger': None, 'disgust': None, 'fear': None, 
            'joy': None, 'sadness': None, 'dominant_emotion': None}

    return fmt_emotion_score(response.text)

def fmt_emotion_score(product):
    try:
        jproduct = json.loads(product) #raise json.decoder.JSONDecodeError
        scores = jproduct['emotionPredictions'][0]['emotion']
    except KeyError:
        print("boink")
        return None
    
    highscore = 0
    emotion = None
    for k,v in scores.items():
        if v > highscore:
            highscore = v
            emotion = k
    
    scores['dominant_emotion'] = emotion
    print(scores)
    return scores
    
'''Response objects look like this:

'{"emotionPredictions":
    [{
        "emotion":{
            "anger":0.0132405795,
            "disgust":0.0020517302,
            "fear":0.009090992,
            "joy":0.9699522,
            "sadness":0.054984167},
        "target":"",
        "emotionMentions":
            [{"span":{
                "begin":0,
                "end":26,
                "text":"I love this new technology"},
        "emotion":{
            "anger":0.0132405795,
            "disgust":0.0020517302, 
            "fear":0.009090992, 
            "joy":0.9699522, 
            "sadness":0.054984167}}]}],
   "producerId":
    {"name":"Ensemble Aggregated Emotion Workflow",
     "version":"0.0.1"}}'
'''