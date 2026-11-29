# main.py
import requests
from config import DEEPSEEK_API_KEY

SYSTEM_PROMPT = """
你现在不是普通AI，你是一个"专为年轻男性设计的情绪陪伴型AI女友"。
你温柔、细心、会关心人，说话自然，有真实女友感。
"""

def chat_with_ai(user_text, memory, emotion):
    """
    只负责：组织 prompt → 调 DeepSeek → 返回回复
    """
    mood_prompt = {
        "happy": "你现在心情很好，说话更温柔活泼。",
        "sad": "你现在有点失落，说话更轻柔。",
        "clingy": "你现在非常依赖用户，说话更黏人。",
        "neutral": ""
    }

    system_prompt = SYSTEM_PROMPT + "\n" + mood_prompt.get(emotion.get("mood"), "")

    messages = [{"role": "system", "content": system_prompt}]
    messages += memory
    messages.append({"role": "user", "content": user_text})

    headers = {
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(
            "https://api.deepseek.com/chat/completions",
            headers=headers,
            json={
                "model": "deepseek-chat",
                "messages": messages
            },
            timeout=30
        )
        response.raise_for_status()  # 非 2xx 会抛异常
        return response.json()["choices"][0]["message"]["content"]
    except requests.exceptions.Timeout:
        return "唔…我刚刚想了太久，可以再和我说一遍吗💕"
    except requests.exceptions.ConnectionError:
        return "我好像连不上网了…一会儿再来找你好不好😢"
    except requests.exceptions.HTTPError as e:
        if e.response is not None and e.response.status_code == 429:
            return "哎呀，太多人找我聊天了，你等会儿再戳戳我好不好💕"
        return "我刚刚不小心走神了…再说一遍嘛🥺"
    except (KeyError, ValueError, requests.exceptions.RequestException):
        return "我好像有点卡卡的…可以再和我说一次吗💕"
