# 深大AI问答助手（RAG Demo）

基于 RAG（检索增强生成）的深圳大学校园问答系统，支持根据本地知识库回答问题。

## 功能

- 用户输入问题，系统从本地知识库检索相关内容
- 将检索结果拼入 Prompt，交给大模型回答
- 模型被限制"只根据资料回答"，资料中没有的信息会明确告知
- 支持流式输出（逐字显示）

## 技术栈

- Python 3.13.9
- Streamlit（网页界面）
- 智谱 GLM-4-Flash（大模型）
- 关键词检索（暂未使用向量 Embedding）

## 项目结构

├── app.py # Streamlit 界面入口
├── api.py # 调用智谱 GLM API
├── rag.py # RAG 核心：读资料、检索、拼 Prompt
├── data/
│ └── knowledge.txt # 知识库（一行一条）
├── .env # API Key
├── .env.example # API Key 模板
└── README.md

## 安装与运行

### 1. 克隆项目
```bash

git clone https://github.com/g66-c/szu-qa-rag-demo

cd szu-qa-rag-demo
```
### 2. 安装依赖
```bash

pip install -r requirements.txt
```

### 3. 配置 API Key
复制环境变量模板，并填入你的智谱 GLM API Key：
```bash

cp .env.example.env
```
编辑 `.env` 文件，内容如下：
```ini

ZAI_API_KEY=sk-你的真实密钥
```

### 4. 启动应用
⚠️ 注意：Streamlit 项目必须使用 `streamlit run`，不能用 `python` 直接执行。
```bash

streamlit run app.py
```

启动后浏览器会自动打开 `http://localhost:8501`。

### 5. 功能验证（测试是否跑通）
- 输入「深大宿舍几人间」 → 应返回知识库中的相关内容
- 输入「今天天气」 → 模型应回复「资料中没有相关信息」



## 踩坑记录

| 问题 | 解决 |
|---|---|
| `streamlit run` vs `python` | Streamlit 项目必须用 `streamlit run app.py`，用 `python` 会报奇怪的错 |
| `.env` 加载 | `load_dotenv()` 写在入口文件 `app.py` 里，可以只加载一次，全项目共享。也可以写在`api.py`里，更具模块化 |
| 流式返回最后一条是字符串 `"[DONE]"` | 用 `isinstance(chunk, str)` 跳过，否则报 `AttributeError` |
| 定义函数，漏掉return返回值，导致传给大模型的content为None |通过写最基础的日志找到报错原因，返回rag_demo.py进行修改  |
| 调用大模型时用错模型导致报错 |返回api.py文件修正  |
| 开启新对话丢失历史 | 用 `st.session_state` 存储对话历史，否则每次交互历史清空 |

## 后续优化方向

- [ ] 用 Embedding 向量检索替代关键词匹配（更准确）
- [ ] 支持上传自定义知识库文件
- [ ] 增加多轮对话上下文