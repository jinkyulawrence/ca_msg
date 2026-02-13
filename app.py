import streamlit as st
import requests

# Page configuration
st.set_page_config(
    page_title="CA에게 익명 메시지 보내기", page_icon="💌", layout="centered"
)

# Custom CSS for better styling
st.markdown(
    """
<style>
    .stTextArea textarea {
        background-color: #f0f2f6;
        border-radius: 10px;
        border: 1px solid #d1d5db;
        padding: 15px;
    }
    .stButton button {
        background-color: #ff4b4b;
        color: white;
        border-radius: 20px;
        border: none;
        padding: 10px 24px;
        font-weight: bold;
        width: 100%;
    }
    .stButton button:hover {
        background-color: #ff6b6b;
    }
    .info-box {
        background-color: #e8f4f8;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #00a8cc;
        margin-bottom: 20px;
    }
    h1 {
        text-align: center;
        color: #333;
    }
    .disclaimer {
        font-size: 0.8rem;
        color: #666;
        text-align: center;
        margin-top: 20px;
    }
</style>
""",
    unsafe_allow_html=True,
)

# Title and introduction
st.title("💌 CA에게 마음 전하기")

st.markdown(
    """
<div class="info-box">
    <strong>👋 안녕하세요! 이곳은 AX 익명 소통 공간입니다.</strong><br><br>
    CA에게 하고 싶은 말이 있다면 언제든 남겨주세요.<br>
    여러분의 목소리가 더 좋은 근무 환경을 만듭니다.<br><br>
    🫶 <strong>동료 칭찬하기</strong>: 고마운 마음을 전해보세요.<br>
    🤔 <strong>익명 질문</strong>: 궁금한 점을 편하게 물어보세요.<br>
    💡 <strong>제안하기</strong>: 더 나은 문화를 위한 아이디어를 주세요.
</div>
""",
    unsafe_allow_html=True,
)

# Disclaimer
st.info("🔒 여러분의 메시지는 **완벽하게 익명**으로 전달됩니다. 안심하고 말씀해주세요.")

# Input form
with st.form("message_form"):
    user_message = st.text_area(
        "메시지 입력",
        height=200,
        placeholder="여기에 내용을 작성해주세요... (비방이나 거친 언어는 삼가주세요 🙏)",
    )

    # Simple spacing
    st.write("")

    submitted = st.form_submit_button("전송하기 🚀")

    if submitted:
        if not user_message.strip():
            st.error("⚠️ 메시지 내용을 입력해주세요.")
        else:
            # Placeholder URL - Replace with actual endpoint
            API_URL = "http://example.com/api"

            try:
                # In a real scenario, you would uncomment the following lines:
                # response = requests.post(API_URL, json={"text": user_message})
                # if response.status_code == 200:
                #     st.balloons()
                #     st.success("메시지가 성공적으로 전달되었습니다! 💌")
                # else:
                #     st.error(f"전송 실패. 상태 코드: {response.status_code}")

                # For demonstration purposes
                print(f"Sending payload: {{'text': '{user_message}'}} to {API_URL}")

                # Show success animation and message
                st.balloons()
                st.success(
                    "메시지가 성공적으로 전달되었습니다! 소중한 의견 감사합니다. 💌"
                )

            except Exception as e:
                st.error(f"오류가 발생했습니다: {e}")

st.markdown(
    '<p class="disclaimer">⚠️ 건전한 소통 문화를 위해 비방이나 거친 언어는 삼가 부탁드립니다.</p>',
    unsafe_allow_html=True,
)
