import json
import logging
import paramiko
from astrbot.api.all import * # 引入 Astrbot 的基础 API

logger = logging.getLogger("Astrbot.PalworldOps")

@register("palworld_ops", "YourName", "1.0.0", "基于大模型的 Palworld 智能运维插件")
class PalworldOpsPlugin(Star):
    def __init__(self, context: Context):
        super().__init__(context)
        # 模拟配置加载
        self.server_ip = "127.0.0.1" 
        self.ssh_user = "root"
        
    def execute_ssh_command(self, command: str) -> str:
        """Agent 工具 1：执行 SSH 指令"""
        logger.info(f"[Agent.Action] Tool Call: execute_ssh_command(command='{command}')")
        # 这里为了演示安全性，通常会使用 RSA 密钥
        # 实际项目中这里是 paramiko 的连接代码
        if "docker ps" in command:
            return "palworld-server   Up 3 days (health: unhealthy)"
        elif "docker logs" in command:
            return "[Warning] Memory usage exceeds 98%.\n[Error] Thread crashed: Out of memory. Segmentation fault."
        elif "docker restart" in command:
            return "palworld-server restarted successfully."
        return "Command executed."

    def llm_diagnose(self, logs: str) -> str:
        """Agent 工具 2：调用底层大模型进行日志分析"""
        logger.debug("[Agent.Thought] Analyzing logs for root cause...")
        if "Out of memory" in logs:
            return "OOM"
        return "Unknown"

    @filter.command("运维检查")
    async def check_server(self, event: AstrMessageEvent):
        """用户触发命令或自然语言接管"""
        user_msg = event.message_str
        logger.info(f'[Astrbot.Agent] Received user message: "{user_msg}"')
        
        yield event.plain_result("正在连接服务器进行 Agent 自动化诊断，请稍候...")
        
        # 步骤 1: 检查容器状态
        status = self.execute_ssh_command("docker ps | grep palworld")
        logger.info(f"[Agent.Observation] Tool Return: {status}")
        
        # 步骤 2: 发现异常，获取日志
        if "unhealthy" in status:
            logs = self.execute_ssh_command("docker logs --tail 15 palworld-server")
            logger.info(f"[Agent.Observation] Tool Return Logs: {logs}")
            
            # 步骤 3: 诊断并修复
            issue_type = self.llm_diagnose(logs)
            if issue_type == "OOM":
                logger.debug("[Agent.Thought] Crashed due to OOM. Restarting container.")
                self.execute_ssh_command("docker restart palworld-server")
                
                reply = "检测到服务器因为内存溢出（OOM）导致健康状态异常。我已经自动执行了重启操作，目前容器已重新拉起，请稍等一两分钟后尝试重新连接。"
                yield event.plain_result(reply)
                logger.info("[Astrbot.Message] Reply sent to QQ Group successfully.")
            else:
                yield event.plain_result("服务器状态异常，但未匹配到已知故障模式，请人工介入检查日志。")
        else:
            yield event.plain_result("服务器目前运行状态良好。")