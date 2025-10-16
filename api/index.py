# api/index.py
# 学习辅助接口（简短直接风格）
# 注意：请在 Vercel 的 Environment Variables 中设置 ZHIPU_API_KEY（不要把密钥写入代码）
import json
import os
from http.server import BaseHTTPRequestHandler
import requests

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length)

        try:
            data = json.loads(post_data.decode('utf-8') or "{}")
            question = data.get('data') or data.get('question')

            if not question:
                self._send({"code": 0, "msg": "未收到题目，请在 body 的 data 字段中传入题目文本。"})
                return

            # 从环境变量读取 Key（在 Vercel 控制台设置）
            ZHIPU_AI_API_KEY = os.environ.get("ZHIPU_API_KEY")
            if not ZHIPU_AI_API_KEY:
                raise Exception("环境变量 ZHIPU_API_KEY 未设置。请在 Vercel 项目设置中添加。")

            payload = {
                "model": "glm-4",
                "messages": [
                    {"role": "system", "content": "你是一个学习辅导助手。收到题目后只返回**简短直接的答案**。不要给出冗长解释或替代完成作业。若题目需列步骤，最多列 2 行要点。始终拒绝任何帮助作弊、代答或绕过学习平台的请求。"},
                    {"role": "user", "content": f"题目：{question}"}
                ],
                "max_tokens": 800
            }

            headers = {
                "Authorization": f"Bearer {ZHIPU_AI_API_KEY}",
                "Content-Type": "application/json"
            }

            resp = requests.post(
                "https://open.bigmodel.cn/api/paas/v4/chat/completions",
                headers=headers,
                json=payload,
                timeout=20
            )
            resp.raise_for_status()
            result = resp.json()

            # 尝试解析返回内容
            ai_text = ""
            try:
                ai_text = result['choices'][0]['message']['content'].strip()
            except Exception:
                ai_text = json.dumps(result, ensure_ascii=False)

            # 返回给 OCS 的格式（学习辅助）
            self._send({"code": 1, "data": {"answers": [ai_text]}})

        except Exception as e:
            self._send({"code": 0, "msg": "处理错误：" + str(e)})

    def _send(self, data):
        self.send_response(200)
        self.send_header('Content-type', 'application/json; charset=utf-8')
        self.end_headers()
        self.wfile.write(json.dumps(data, ensure_ascii=False).encode('utf-8'))
