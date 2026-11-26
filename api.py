import os
from dotenv import load_dotenv
from zai import ZhipuAiClient

load_dotenv()


my_key = os.getenv("ZAI_API_KEY")
if not my_key:
    raise SystemExit("未找到 ZAI_API_KEY，请在 .env 文件中配置")

client = ZhipuAiClient(api_key=my_key)


def ask_llm(messages):


    try:
        response = client.chat.completions.create(
            model="glm-4-flash",
            messages=messages,
            temperature=0.6,
            stream = True
        )
        return response
    except Exception as e:
        return str(e)
