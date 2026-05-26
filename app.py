import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

st.title('Chatbot')

# mesaj geçmişini saklama
if 'messages' not in st.session_state:
    st.session_state.messages = [
        {'role' : 'system', 'content' : 'Sen yardımcı bir asistansın.'}
    ]

# geçmiş mesajları göster
for msg in st.session_state.messages:
    if msg['role'] != 'system':
        st.chat_message(msg['role']).write(msg['content'])

# kullanıcı girişi
if kullanici := st.chat_input('Mesajınızı yazın'):
    
    st.session_state.messages.append({'role': 'user', 'content': kullanici})

    st.chat_message('user').write(kullanici)

    response = client.chat.completions.create(
        model='gpt-4o-mini',
        messages=st.session_state.messages
    )

    cevap = response.choices[0].message.content

    st.session_state.messages.append({'role': 'assistant', 'content': cevap})

    st.chat_message('assistant').write(cevap)

    pass