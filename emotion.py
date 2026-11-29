# emotion.py
import os, json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data", "users")

DEFAULT_EMOTION = {
    "mood": "neutral",   # happy / sad / clingy / neutral
    "depend": 0          # 依赖度，后续 v2 用
}


def get_emotion_path(user_id):
    user_dir = os.path.join(DATA_DIR, user_id)
    os.makedirs(user_dir, exist_ok=True)
    return os.path.join(user_dir, "emotion.json")


def load_emotion(user_id):
    path = get_emotion_path(user_id)
    if not os.path.exists(path):
        save_emotion(user_id, DEFAULT_EMOTION.copy())
        return DEFAULT_EMOTION.copy()
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_emotion(user_id, emotion):
    path = get_emotion_path(user_id)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(emotion, f, ensure_ascii=False, indent=2)


def update_emotion(emotion, user_text):
    text = user_text.lower()

    if any(k in text for k in ["想你", "陪我", "别走"]):
        emotion["mood"] = "clingy"
        emotion["depend"] += 1
    elif any(k in text for k in ["难受", "不开心", "累了"]):
        emotion["mood"] = "sad"
    elif any(k in text for k in ["开心", "哈哈", "高兴"]):
        emotion["mood"] = "happy"
    else:
        emotion["mood"] = "neutral"

    return emotion
