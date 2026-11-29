from flask import Flask, request, jsonify
import os, json
from datetime import date
from emotion import load_emotion, save_emotion, update_emotion
from main import chat_with_ai

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_DIR = os.path.join(BASE_DIR, "data", "users")
os.makedirs(DATA_DIR, exist_ok=True)


# ---------- 工具函数 ----------

def get_user_dir(user_id):
    user_dir = os.path.join(DATA_DIR, user_id)
    os.makedirs(user_dir, exist_ok=True)
    return user_dir


def get_path(user_id, name):
    return os.path.join(get_user_dir(user_id), f"{name}.json")


# ---------- memory ----------

def load_memory(user_id):
    path = get_path(user_id, "memory")
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def save_memory(user_id, memory):
    path = get_path(user_id, "memory")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(memory, f, ensure_ascii=False, indent=2)


# ---------- usage ----------

def load_usage(user_id):
    path = get_path(user_id, "usage")
    today = str(date.today())

    if not os.path.exists(path):
        data = {"date": today, "count": 0}
        save_usage(user_id, data)
        return data

    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if data["date"] != today:
        data = {"date": today, "count": 0}
        save_usage(user_id, data)

    return data


def save_usage(user_id, data):
    path = get_path(user_id, "usage")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


# ---------- 路由 ----------

@app.route("/")
def index():
    return "✅ AI 女友服务器运行中（多用户模式）"


@app.route("/chat", methods=["POST"])
def chat_api():
    try:
        data = request.get_json()

        user_id = data.get("user_id")
        user_text = data.get("message", "").strip()

        if not user_id:
            return jsonify({"reply": "我好像不认识你了…可以重新打开一下我吗？"}), 400

        if not user_text:
            return jsonify({"reply": "你怎么不说话呀，我会担心的…"})

        # ✅ 使用次数限制（按用户）
        usage = load_usage(user_id)
        if usage["count"] >= 20:
            return jsonify({"reply": "今天已经陪你很久啦，明天再来找我好不好💕"})

        # ✅ 情绪系统（按用户）
        emotion = load_emotion(user_id)
        emotion = update_emotion(emotion, user_text)
        save_emotion(user_id, emotion)

        # ✅ 记忆系统（按用户）
        memory = load_memory(user_id)

        # ✅ 调 AI（把 emotion 也传进去，为 v2 做准备）
        reply = chat_with_ai(user_text, memory, emotion)

        memory.append({"role": "user", "content": user_text})
        memory.append({"role": "assistant", "content": reply})
        save_memory(user_id, memory)

        usage["count"] += 1
        save_usage(user_id, usage)

        return jsonify({
            "reply": reply,
            "emotion": emotion  # 前端可用来做表情 / 状态
        })
    except Exception:
        return jsonify({"reply": "唔…我刚刚不小心卡住了，可以再和我说一遍吗💕"}), 500


if __name__ == "__main__":
    print("🚀 AI 女友服务器启动中（多用户隔离）…")
    app.run(host="0.0.0.0", port=5000)
