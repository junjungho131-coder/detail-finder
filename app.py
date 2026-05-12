import streamlit as st
import pandas as pd
from openai import OpenAI
import time

# 1. 페이지 세팅 (진짜 서비스 같은 이름과 아이콘)
st.set_page_config(page_title="Detail Finder | 초개인화 미디어 탐색 엔진", page_icon="🔍", layout="wide")

@st.cache_data
def load_data():
    return pd.read_csv("data.csv")

df = load_data()

# 2. 사이드바 (DB 노출 삭제, 개발자 엔진 설정 느낌으로 위장)
with st.sidebar:
    st.header("⚙️ Engine Settings")
    st.markdown("현재 Open Beta 테스트 기간입니다. 원활한 검색 엔진 구동을 위해 할당받은 API Key를 입력해 주세요.")
    api_key = st.text_input("🔑 API Key 입력", type="password")
    
    st.divider()
    st.caption("Engine Version: v1.0.5 Beta")
    st.caption("Status: All systems operational 🟢")

# 3. 메인 화면 헤더 (모던한 스타트업 느낌의 디자인)
st.markdown("<h1 style='text-align: center; color: #1E1E1E; font-weight: 800;'>🔍 Detail Finder</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #666666; font-size: 1.2em;'>당신이 상상하는 오리지널 씬, 텍스트 한 줄로 찾아드립니다.</p>", unsafe_allow_html=True)
st.divider()

# 4. 화면 분할 (입력창과 검색 팁)
col1, col2 = st.columns([2, 1])

with col1:
    user_input = st.text_area(
        "어떤 작품을 찾고 싶으신가요?", 
        placeholder="예: 지능적으로 함정을 파는 생존물. 흔한 하렘 전개 절대 없는 걸로.",
        height=150,
        label_visibility="collapsed" # 라벨을 숨겨서 더 깔끔하게
    )

with col2:
    st.markdown("#### 💡 100% 매칭을 위한 검색 팁")
    st.markdown(
        """
        <div style='background-color: #F8F9FA; padding: 15px; border-radius: 10px; font-size: 0.9em;'>
            아래 요소를 섞어 쓰면 AI가 더 정확하게 분석합니다.<br><br>
            ✔️ <b>주인공 성향</b> (예: 천재, 냉혹함, 워커홀릭)<br>
            ✔️ <b>핵심 메커니즘</b> (예: 치밀한 심리전, 건축/토목)<br>
            ✔️ <b>작품 분위기</b> (예: 씁쓸함, 광기, 건조함)<br>
            ✔️ <b>지뢰 피하기</b> (예: 용두사미 전개, 개연성 붕괴 제외)
        </div>
        """, unsafe_allow_html=True
    )
    st.markdown("<br>", unsafe_allow_html=True)
    # 꽉 차는 버튼 디자인
    submit_btn = st.button("🚀 탐색 엔진 가동", use_container_width=True, type="primary")

# 5. 검색 로직 및 결과 UI
if submit_btn:
    if not api_key:
        st.error("👈 왼쪽 설정 창에 API Key를 먼저 연결해 주세요.")
    elif not user_input:
        st.warning("찾고 싶은 작품의 디테일을 먼저 입력해 주세요.")
    else:
        # 진짜 서비스처럼 보이도록 약간의 로딩 딜레이 추가
        with st.spinner("AI가 수만 개의 미디어 메타데이터를 해부 중입니다... 🧠"):
            try:
                time.sleep(1) # 시연 시 극적인 효과를 위한 1초 대기
                client = OpenAI(api_key=api_key)
                db_text = df.to_string(index=False)
                
                prompt = f"""
                [지시사항]
                당신은 까다로운 취향을 가진 서브컬처 및 미디어 콘텐츠 추천 전문가입니다.
                사용자의 [검색 조건]과 [데이터베이스]의 작품들을 비교하여 가장 일치하는 작품 딱 1개를 골라주세요.
                
                [데이터베이스]
                {db_text}
                
                [검색 조건]
                {user_input}
                
                [출력 형식]
                반드시 아래 양식을 지켜주세요.
                ### 🎯 추천 작품: 《작품명》 (매체)
                * **엔진 매칭 포인트:** (이 작품의 어떤 설정이 사용자 요구와 맞는지)
                * **퀄리티 리포트:** (사용자가 피하고 싶어하는 결함이 이 작품에 없다는 증명)
                """

                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[{"role": "user", "content": prompt}],
                    temperature=0.7
                )
                
                st.divider()
                st.success("✅ 사용자님의 취향과 완벽하게 일치하는 작품을 찾았습니다!")
                
                # 결과를 예쁜 박스로 감싸서 출력
                st.markdown(
                    f"""
                    <div style='border-left: 5px solid #2E86C1; padding-left: 15px; background-color: #F4F6F6; padding: 20px; border-radius: 5px;'>
                        {response.choices[0].message.content}
                    </div>
                    """, 
                    unsafe_allow_html=True
                )

            except Exception as e:
                st.error(f"서버 접속 오류가 발생했습니다. API 상태를 확인해 주세요.")

# 6. 진짜 사이트 같은 푸터(Footer) 영역
st.markdown("<br><br><br>", unsafe_allow_html=True)
st.markdown(
    """
    <div style='text-align: center; color: #A6ACAF; font-size: 0.8em; border-top: 1px solid #E5E7E9; padding-top: 20px;'>
        © 2026 Detail Finder Inc. All rights reserved.<br>
        이용약관 | 개인정보처리방침 | 제휴 및 B2B 데이터 문의: contact@detailfinder.io
    </div>
    """, 
    unsafe_allow_html=True
)