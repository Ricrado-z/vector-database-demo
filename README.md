# 向量数据库示例项目

这个项目演示了如何使用 OpenAI Embeddings API 和 FAISS 向量数据库进行语义搜索。

## 环境配置

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置 API Key

复制 `.env.example` 文件为 `.env`：

```bash
cp .env.example .env
```

然后编辑 `.env` 文件，填入你的真实 API Key：

```
OPENAI_API_KEY=your-api-key-here
OPENAI_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
```

### 3. 运行代码

```bash
# 运行基础 embedding 计算示例
python 1-embedding计算.py

# 运行 FAISS 向量数据库示例
python 2-embedding-faiss-元数据.py
```

## 文件说明

- `1-embedding计算.py`: 基础的 embedding 向量计算示例
- `2-embedding-faiss-元数据.py`: 使用 FAISS 进行向量检索和元数据管理的完整示例
- `.env`: 存储敏感信息（API Key），不会上传到 Git
- `.env.example`: 配置文件模板，可以安全地上传到 Git
- `requirements.txt`: Python 依赖包列表

## 注意事项

⚠️ **重要**: 
- 不要将 `.env` 文件上传到 Git 仓库
- `.gitignore` 文件已经配置好，会自动忽略 `.env` 文件
- 如果需要分享项目，分享 `.env.example` 文件即可

