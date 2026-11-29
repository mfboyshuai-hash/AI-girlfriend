import os

# DeepSeek API Key：从环境变量读取，请勿硬编码在代码中！
# 获取地址：https://platform.deepseek.com/
# 用法：复制 .env.example 为 .env 并填入密钥，或直接设置环境变量 DEEPSEEK_API_KEY
DEEPSEEK_API_KEY = os.environ.get("DEEPSEEK_API_KEY", "")
