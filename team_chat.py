from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import TextMentionTermination
from autogen_core.models import ModelFamily
from autogen_agentchat.ui import Console
from client.ag_client import create_openai_model_client
from agents.ag import *
from dotenv import load_dotenv
import asyncio
import os

load_dotenv()


async def run_software_development_team():
    model_client = create_openai_model_client(
        model="glm-4.6",
        key=os.getenv("Z_API_KEY"),
        base_url="https://open.bigmodel.cn/api/paas/v4/",
        model_info={
            "vision": True,
            "function_calling": True,
            "json_output": True,
            "family": ModelFamily.UNKNOWN,
            "structured_output": True,
        },
    )

    product_manager = create_product_manager(model_client)
    engineer = create_engineer(model_client)
    code_reviewer = create_code_reviewer(model_client)
    user_proxy = create_user_proxy()

    team_chat = RoundRobinGroupChat(
        participants=[product_manager, engineer, code_reviewer, user_proxy],
        termination_condition=TextMentionTermination("TERMINATE"),
        max_turns=20,
    )

    task = """我们需要开发一个比特币价格显示应用，具体要求如下：
            核心功能：
            - 实时显示比特币当前价格（USD）
            - 显示24小时价格变化趋势（涨跌幅和涨跌额）
            - 提供价格刷新功能

            技术要求：
            - 使用 Streamlit 框架创建 Web 应用
            - 界面简洁美观，用户友好
            - 添加适当的错误处理和加载状态

            请团队协作完成这个任务，从需求分析到最终实现。"""

    result = await Console(team_chat.run_stream(task=task))
    return result


if __name__ == "__main__":
    try:
        result = asyncio.run(run_software_development_team())
        print("Succeedd" if result else "Failed")
    except ValueError as e:
        print(f"❌: {e}")
    except Exception as e:
        print(f"❌: {e}")
        import traceback
        traceback.print_exc()
