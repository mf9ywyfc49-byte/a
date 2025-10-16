# ocs-ai-helper (学习辅助版)
这是一个用于部署到 Vercel 的学习辅助接口示例。接口会把用户题目转发至智谱 AI（BigModel），并返回**简短直接**的答案或要点，**仅用于学习与理解，不可用于替代答题或作弊**。

## 使用步骤
1. 在本地将此文件夹上传至一个新的 GitHub 仓库（例如：ocs-ai-helper）。
2. 在 Vercel 控制台通过 GitHub 导入项目并部署。
3. 在 Vercel 项目设置 -> Environment Variables 添加：
   - Name: ZHIPU_API_KEY
   - Value: <你的智谱 AI Key>
4. 部署完成后，你会得到类似 `https://ocs-ai-helper-xxxx.vercel.app` 的域名，
   OCS 中配置的 URL 为 `https://你的域名/api/`

## OCS 配置示例
```json
{
  "contentType": "json",
  "data": { "data": "{{question}}" },
  "handler": "return (res)=>res.code === 1 ? res.data.answers : undefined",
  "method": "POST",
  "name": "智谱AI学习助手（简短版）",
  "type": "GM_xmlhttpRequest",
  "url": "https://你的域名/api/"
}
```

## 运行说明
- 请勿将 ZHIPU_API_KEY 写入代码或公开提交到公共仓库。
- 本项目仅作学习辅助用途，不得用于自动答题、考试代答或任何违规用途。
