import streamlit as st
import math

# ── 페이지 설정 ──────────────────────────────────────────────
st.set_page_config(
    page_title="고급 계산기",
    page_icon="🧮",
    layout="centered",
)

# ── 커스텀 CSS ───────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Noto+Sans+KR:wght@300;500;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Noto Sans KR', sans-serif;
    }
    .stApp {
        background: linear-gradient(135deg, #0f0f1a 0%, #1a1a2e 50%, #16213e 100%);
        min-height: 100vh;
    }
    .title-box {
        text-align: center;
        padding: 2rem 0 1rem;
    }
    .title-box h1 {
        font-family: 'Space Mono', monospace;
        font-size: 2.2rem;
        color: #00f5d4;
        letter-spacing: 0.1em;
        margin-bottom: 0.2rem;
    }
    .title-box p {
        color: #8892b0;
        font-size: 0.9rem;
    }
    .result-box {
        background: rgba(0, 245, 212, 0.05);
        border: 1px solid rgba(0, 245, 212, 0.3);
        border-radius: 12px;
        padding: 1.2rem 1.5rem;
        margin: 1rem 0;
        font-family: 'Space Mono', monospace;
        font-size: 1.6rem;
        color: #00f5d4;
        text-align: right;
        min-height: 70px;
        word-break: break-all;
    }
    .error-box {
        background: rgba(255, 85, 85, 0.08);
        border: 1px solid rgba(255, 85, 85, 0.4);
        border-radius: 12px;
        padding: 1rem 1.5rem;
        color: #ff5555;
        font-size: 0.9rem;
    }
    .section-label {
        color: #8892b0;
        font-size: 0.75rem;
        letter-spacing: 0.15em;
        text-transform: uppercase;
        margin-bottom: 0.3rem;
    }
    div[data-testid="stSelectbox"] label,
    div[data-testid="stNumberInput"] label {
        color: #ccd6f6 !important;
        font-size: 0.85rem;
    }
    div[data-testid="stButton"] button {
        background: linear-gradient(135deg, #00f5d4, #0096c7);
        color: #0f0f1a;
        font-weight: 700;
        font-family: 'Space Mono', monospace;
        border: none;
        border-radius: 8px;
        padding: 0.6rem 2rem;
        font-size: 1rem;
        width: 100%;
        transition: opacity 0.2s;
    }
    div[data-testid="stButton"] button:hover {
        opacity: 0.85;
    }
    .stTabs [data-baseweb="tab"] {
        color: #8892b0;
        font-family: 'Space Mono', monospace;
        font-size: 0.85rem;
    }
    .stTabs [aria-selected="true"] {
        color: #00f5d4 !important;
        border-bottom: 2px solid #00f5d4 !important;
    }
    hr {
        border-color: rgba(255,255,255,0.07);
    }
</style>
""", unsafe_allow_html=True)

# ── 타이틀 ───────────────────────────────────────────────────
st.markdown("""
<div class="title-box">
    <h1>🧮 CALCULATOR</h1>
    <p>사칙연산 · 모듈러 · 지수 · 로그 연산</p>
</div>
""", unsafe_allow_html=True)

# ── 계산 함수 ────────────────────────────────────────────────
def calculate(op, a, b=None):
    """연산 수행 후 (result, error) 반환"""
    try:
        if op == "덧셈 (a + b)":
            return a + b, None
        elif op == "뺄셈 (a - b)":
            return a - b, None
        elif op == "곱셈 (a × b)":
            return a * b, None
        elif op == "나눗셈 (a ÷ b)":
            if b == 0:
                return None, "0으로 나눌 수 없습니다."
            return a / b, None
        elif op == "모듈러 (a mod b)":
            if b == 0:
                return None, "0으로 나눌 수 없습니다."
            return a % b, None
        elif op == "지수 (a ^ b)":
            return a ** b, None
        elif op == "제곱근 (√a)":
            if a < 0:
                return None, "음수의 제곱근은 실수 범위에서 정의되지 않습니다."
            return math.sqrt(a), None
        elif op == "자연로그 ln(a)":
            if a <= 0:
                return None, "로그는 양수에서만 정의됩니다."
            return math.log(a), None
        elif op == "상용로그 log₁₀(a)":
            if a <= 0:
                return None, "로그는 양수에서만 정의됩니다."
            return math.log10(a), None
        elif op == "임의밑 로그 logb(a)":
            if a <= 0:
                return None, "진수(a)는 양수여야 합니다."
            if b <= 0 or b == 1:
                return None, "밑(b)은 양수이고 1이 아니어야 합니다."
            return math.log(a, b), None
    except OverflowError:
        return None, "결과값이 너무 큽니다."
    except Exception as e:
        return None, str(e)

# ── 연산 분류 ────────────────────────────────────────────────
TWO_OPERAND_OPS = [
    "덧셈 (a + b)",
    "뺄셈 (a - b)",
    "곱셈 (a × b)",
    "나눗셈 (a ÷ b)",
    "모듈러 (a mod b)",
    "지수 (a ^ b)",
    "임의밑 로그 logb(a)",
]
ONE_OPERAND_OPS = [
    "제곱근 (√a)",
    "자연로그 ln(a)",
    "상용로그 log₁₀(a)",
]

# ── 탭 구성 ──────────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs(["➕ 사칙연산", "🔁 모듈러", "📈 지수·거듭제곱", "📊 로그연산"])

def render_calc(ops, key_prefix):
    """공통 계산기 UI 렌더링"""
    op = st.selectbox("연산 선택", ops, key=f"{key_prefix}_op")
    needs_two = op in TWO_OPERAND_OPS

    col1, col2 = st.columns(2) if needs_two else (st.columns(1)[0], None)
    with col1:
        label_a = "a (진수)" if "로그" in op and "임의밑" in op else "a"
        a = st.number_input(f"값 {label_a}", value=0.0, format="%g", key=f"{key_prefix}_a")
    if needs_two and col2:
        with col2:
            label_b = "b (밑)" if "임의밑" in op else "b"
            b = st.number_input(f"값 {label_b}", value=2.0 if "로그" in op else 1.0,
                                format="%g", key=f"{key_prefix}_b")
    else:
        b = None

    st.write("")
    if st.button("계산하기", key=f"{key_prefix}_btn"):
        result, error = calculate(op, a, b)
        if error:
            st.markdown(f'<div class="error-box">⚠️ {error}</div>', unsafe_allow_html=True)
        else:
            # 정수면 정수로, 아니면 소수점 10자리
            display = int(result) if isinstance(result, float) and result.is_integer() else f"{result:.10g}"
            st.markdown(f'<div class="result-box">= {display}</div>', unsafe_allow_html=True)

# ── 각 탭 ────────────────────────────────────────────────────
with tab1:
    st.markdown('<p class="section-label">Basic Arithmetic</p>', unsafe_allow_html=True)
    render_calc(["덧셈 (a + b)", "뺄셈 (a - b)", "곱셈 (a × b)", "나눗셈 (a ÷ b)"], "arith")

with tab2:
    st.markdown('<p class="section-label">Modular Operation</p>', unsafe_allow_html=True)
    st.info("나눗셈의 **나머지**를 구합니다. 예) 17 mod 5 = 2")
    render_calc(["모듈러 (a mod b)"], "mod")

with tab3:
    st.markdown('<p class="section-label">Exponentiation</p>', unsafe_allow_html=True)
    st.info("거듭제곱 및 제곱근을 계산합니다.")
    render_calc(["지수 (a ^ b)", "제곱근 (√a)"], "exp")

with tab4:
    st.markdown('<p class="section-label">Logarithm</p>', unsafe_allow_html=True)
    st.info("자연로그(e), 상용로그(10), 또는 임의의 밑을 선택할 수 있습니다.")
    render_calc(["자연로그 ln(a)", "상용로그 log₁₀(a)", "임의밑 로그 logb(a)"], "log")

# ── 하단 안내 ────────────────────────────────────────────────
st.divider()
st.markdown("""
<p style="text-align:center; color:#4a5568; font-size:0.78rem; font-family:'Space Mono',monospace;">
Built with Streamlit · Python math library
</p>
""", unsafe_allow_html=True)
