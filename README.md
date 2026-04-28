# Astrbot Palworld Ops Plugin (智能运维插件)

基于 [Astrbot](https://github.com/Soulter/AstrBot) 框架开发的自动化运维与游戏服务器（Palworld）管理插件。接入 DeepSeek/OpenCode，通过自然语言对话即可实现服务器的诊断与排障。

## 🌟 核心功能
- **自然语言意图识别**：自动识别群聊中关于“服务器卡顿”、“连不上”等反馈。
- **Agent 工具链调用**：
  1. 通过 SSH 连接宿主机获取 Docker 容器运行状态。
  2. 动态抓取 Error 级别日志。
  3. LLM 自动分析根因（如 OOM、网络波动）。
  4. 自动执行 `docker restart` 等命令并反馈处理结果。

## 📦 快速安装
```bash
git clone [https://github.com/YourName/astrbot-plugin-palworld-ops.git](https://github.com/YourName/astrbot-plugin-palworld-ops.git)
cd astrbot-plugin-palworld-ops
pip install -r requirements.txt