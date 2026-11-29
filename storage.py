import os, json
from datetime import date
from emotion import DEFAULT_EMOTION

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
USER_DIR = os.path.join(BASE_DIR, "data", "users")

def ensure_user_dir(user_id):
    path = os.path.join(USER_DIR, user_id)
    os.makedirs(path, exist_ok=True)
    return path


# ===== Memory =====
def load_memory(user_id):
    path = ensure_user_dir(user_id)
    file = os.path.join(path, "memory.json")
    if not os.path.exists(file):
        return []
    with open(file, "r", encoding="utf-8") as f:
        return json.load(f)

def save_memory(user_id, memory):
    path = ensure_user_dir(user_id)
    file = os.path.join(path, "memory.json")
    with open(file, "w", encoding="utf-8") as f:
        json.dump(memory, f, ensure_ascii=False, indent=2)


# ===== Emotion =====
def load_emotion(user_id):
    path = ensure_user_dir(user_id)
    file = os.path.join(path, "emotion.json")
    if not os.path.exists(file):
        save_emotion(user_id, DEFAULT_EMOTION)
        return DEFAULT_EMOTION
    with open(file, "r", encoding="utf-8") as f:
        return json.load(f)

def save_emotion(user_id, emotion):
    path = ensure_user_dir(user_id)
    file = os.path.join(path, "emotion.json")
    with open(file, "w", encoding="utf-8") as f:
        json.dump(emotion, f, ensure_ascii=False, indent=2)


# ===== Usage =====
def load_usage(user_id):
    path = ensure_user_dir(user_id)
    file = os.path.join(path, "usage.json")
    today = str(date.today())

    if not os.path.exists(file):
        data = {"date": today, "count": 0}
        save_usage(user_id, data)
        return data

    with open(file, "r", encoding="utf-8") as f:
        data = json.load(f)

    if data["date"] != today:
        data = {"date": today, "count": 0}
        save_usage(user_id, data)

    return data

def save_usage(user_id, usage):
    path = ensure_user_dir(user_id)
    file = os.path.join(path, "usage.json")
    with open(file, "w", encoding="utf-8") as f:
        json.dump(usage, f, ensure_ascii=False, indent=2)
