import os
from openai import OpenAI
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

input_texts = "我想知道迪士尼的退票政策"

# 从环境变量读取配置
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL", "https://dashscope.aliyuncs.com/compatible-mode/v1")
)

completion = client.embeddings.create(
    model="text-embedding-v4",
    input=input_texts
)

print(completion.model_dump_json())