# 💕 AI 女友 — 情绪陪伴型对话 AI

> 专为年轻男性设计的情绪陪伴型 AI 对话实验项目，由 [飞飞科技](https://feifeitech.work) 开发。

> ⚠️ **重要声明**：本项目仅供 18 周岁以上成年人进行技术研究使用。请遵守《人工智能暂行管理办法》等相关法律法规。AI 无法替代真实的人际关系，请理性使用。

## ✨ 功能特性

- 💬 **对话陪伴**：基于 DeepSeek 大模型，温柔、自然、有真实女友感的对话风格
- 🧠 **记忆系统**：按用户持久化保存对话历史，实现长期记忆
- 💗 **情绪系统**：根据聊天内容实时识别情绪（开心 / 难过 / 黏人 / 平静），调整回复语气
- 👥 **多用户支持**：user_id 隔离，每位用户独立记忆与情绪状态
- ⏱️ **使用保护**：每人每天 20 次对话上限，防止滥用

## 🛠 技术栈

| 层 | 技术 |
|----|------|
| 后端 | Python · Flask |
| AI 模型 | DeepSeek Chat API |
| 前端 | 原生 HTML + CSS + JavaScript |
| 存储 | 本地 JSON 文件（按用户隔离） |

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置 API Key

```bash
# 复制示例配置
cp .env.example .env
# 编辑 .env，填入你的 DeepSeek 密钥（获取：https://platform.deepseek.com/）
```

### 3. 启动服务

```bash
python server.py   # 后端运行在 5000 端口
```

**前端部署说明**：`web/index.html` 使用相对路径 `/chat` 请求后端，因此前端页面需要与后端**同域部署**。推荐方式：

- 用 Nginx 托管 `web/index.html`，并将 `/chat` 反向代理到 `127.0.0.1:5000`：

```nginx
location / {
    root /path/to/ai-girlfriend/web;
    index index.html;
}
location /chat {
    proxy_pass http://127.0.0.1:5000/chat;
}
```

### 4. 验证

```bash
# 后端健康检查
curl http://localhost:5000/

# 发一条测试消息
curl -X POST http://localhost:5000/chat \
  -H "Content-Type: application/json" \
  -d '{"user_id": "test_user", "message": "你好呀"}'
```

## 📁 目录结构

```
ai-girlfriend/
├── main.py          # DeepSeek 调用与 prompt 组织
├── server.py        # Flask 服务器与路由
├── config.py        # 配置（API Key 从环境变量读取）
├── emotion.py       # 情绪系统
├── storage.py       # 存储系统（记忆 / 情绪 / 用量）
├── web/
│   └── index.html   # 聊天前端页面
├── requirements.txt # Python 依赖
└── .env.example     # 环境变量示例
```

## 🔌 API 说明

### POST /chat

```json
{
  "user_id": "用户唯一标识",
  "message": "用户输入的内容"
}
```

返回：

```json
{
  "reply": "AI 的回复",
  "emotion": { "mood": "happy", "depend": 0 }
}
```

## 📜 合规声明

- 本项目仅面向 **18 周岁以上成年人**，未成年人请勿使用
- 遵守《人工智能暂行管理办法》等相关法律法规
- 项目中的用户数据（记忆、情绪等）均存储在本地，请勿将含个人信息的 `data/` 目录上传到公开仓库

## 📄 License

MIT License
