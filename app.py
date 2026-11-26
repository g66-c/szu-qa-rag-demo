import streamlit as st
from api import ask_llm
from rag_demo import load_knowledge,retrieve,build_prompt

st.title("深大AI助手")

lines = load_knowledge('data/knowledge.txt')

st.set_page_config(
    page_title="深圳大学AI问答助手",
    page_icon="🤩",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={}
)

if "messages" not in st.session_state:
    st.session_state.messages = []

for i in st.session_state.messages:
    if i["role"]=="user":
        st.chat_message("user").write(i["content"])
    else:
        st.chat_message("assistant").write(i["content"])


SYSTEM_PROMPT = "你是热情的深圳大学AI问答助手"

prompt = st.chat_input("问点什么吧")
if prompt:
    st.chat_message("user").write(prompt)


    retrieved = retrieve(prompt,lines)

    print(f"检测到{retrieved}")

    rag_prompt = build_prompt(prompt, retrieved)

    print(f"总提示词：{rag_prompt}")

    messages = [
        {"role": "system", "content":SYSTEM_PROMPT},
        *st.session_state.messages,
        {"role": "user", "content":rag_prompt}

    ]

    print(f"消息：{messages}")

    st.session_state.messages.append({"role": "user", "content": prompt})

    full_response = ""
    message = st.empty()


    for chunk in ask_llm(messages):

        print(f"原始字符串{chunk},类型{type(chunk)}")

        if isinstance(chunk,str):
            full_response += chunk

        else:
            try:
                content = chunk.choices[0].delta.content
            except Exception as e:
                print(f"报错{e}")
                content = ""

        if content:
            full_response += content
            message.chat_message("assistant").write(full_response)
    print(f"模型回答{full_response}")
    st.session_state.messages.append({"role": "assistant", "content":full_response})