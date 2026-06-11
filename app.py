import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="Gemini 챗봇", page_icon="💬")
st.title("💬 Gemini 챗봇")

api_key = st.secrets["GEMINI_API_KEY"]

with st.sidebar:
    st.header("설정")
    model_name = st.selectbox("모델", ["gemini-2.5-flash", "gemini-1.5-flash", "gemini-1.5-pro", "gemini-2.0-flash"])

st.divider()

question = st.text_area("질문을 입력하세요", height=150, placeholder="무엇이든 물어보세요...")

if st.button("전송", type="primary", use_container_width=True):
    if not question.strip():
        st.warning("질문을 입력해주세요.")
    else:
        with st.spinner("응답 생성 중..."):
            try:
                genai.configure(api_key=api_key)
                model = genai.GenerativeModel(model_name)
                response = model.generate_content(question)
                st.success("응답")
                st.markdown(response.text)
            except Exception as e:
                st.error(f"오류: {e}")
