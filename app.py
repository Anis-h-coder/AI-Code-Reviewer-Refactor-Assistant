import streamlit as st
import difflib
import ast
from auth import require_login
from formatter import format_code
from services.llm_service import ai_refactor, ai_bug_detection, ai_fix_syntax
from core.static_analyzer import analyze_static
from core.security_scanner import scan_security
from core.scoring_engine import calculate_score

st.set_page_config(page_title="AI Code Reviewer Pro", layout="wide")

require_login()

# ---------------- LOAD CSS ----------------
with open("assets/styles.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ---------------- MAIN TITLE (UNCHANGED) ----------------
st.markdown(
    """
    <h1 style='margin-top:0px; padding-top:0px;'>
        AI Code Reviewer & Refactor Assistant
    </h1>
    """,
    unsafe_allow_html=True
)

st.sidebar.markdown(
    """
    <div style="text-align:center;">
        <img src="https://img.icons8.com/fluency/96/source-code.png" width="80">
        <h3 style="margin-top:5px;">AI Code Reviewer</h3>
    </div>
    """,
    unsafe_allow_html=True
)
st.sidebar.markdown("---")

# ---------------- SESSION INIT ----------------
if "history" not in st.session_state:
    st.session_state.history = []

if "analysis_done" not in st.session_state:
    st.session_state.analysis_done = False

# ---------------- UTIL ----------------
def is_valid_python(code):
    try:
        ast.parse(code)
        return True, None
    except SyntaxError as e:
        return False, str(e)

# ---------------- SIDEBAR RENDER FUNCTION ----------------
def render_sidebar():

    st.sidebar.markdown("## 👤 User Panel")
    st.sidebar.markdown(
        """
        <div style="
          padding:12px;
          border-radius:14px;
          background: linear-gradient(90deg,#2563EB,#4F46E5);
          color:white;
          font-weight:600;">
          Logged in as: admin
        </div>
        """,
        
        unsafe_allow_html=True
    )

    st.sidebar.markdown("---")
    st.sidebar.markdown("## 🤖 Model Info")
    st.sidebar.info("Model: phi3 (Fast Mode)")

    st.sidebar.markdown("---")
    st.sidebar.markdown("## 📊 Scan Analytics")

    total_scans = len(st.session_state.history)

    if total_scans > 0:
        avg_improvement = sum(
            item["after"] - item["before"]
            for item in st.session_state.history
        ) / total_scans
    else:
        avg_improvement = 0

    st.sidebar.metric("Total Scans", total_scans)
    st.sidebar.metric("Avg Score Improvement", round(avg_improvement, 2))

    st.sidebar.markdown("---")
    st.sidebar.markdown("## 📜 Recent Scans")

    for i, item in enumerate(st.session_state.history[-5:]):
        st.sidebar.write(f"Scan {i+1}: {item['before']} → {item['after']}")

    st.sidebar.markdown("---")

    if st.sidebar.button("🚪 Logout"):
        st.session_state.logged_in = False
        st.rerun()


# Render sidebar
render_sidebar()

# ---------------- INPUT ----------------
input_option = st.radio("", ["📂 Upload File", "✍️ Paste Code"], horizontal=True)

code = None

if input_option == "📂 Upload File":
    uploaded_file = st.file_uploader("Upload Python File", type=["py"])
    if uploaded_file:
        code = uploaded_file.read().decode("utf-8")
else:
    code = st.text_area("Paste Python Code", height=300)

analyze_clicked = st.button("🚀 Analyze Code")

# ---------------- ANALYSIS START ----------------
if analyze_clicked and code and code.strip():

    static_data = analyze_static(code)
    security = scan_security(code)
    original_score = calculate_score(static_data, security)

    st.session_state.original_score = original_score
    st.session_state.original_code = code
    st.session_state.analysis_done = True

    st.rerun()

# ---------------- MAIN UI ----------------
if st.session_state.analysis_done:

    original_score = st.session_state.original_score
    code = st.session_state.original_code

    tabs = st.tabs([
        "📊 Overview",
        "🐞 Bug Detection",
        "🤖 AI Refactor",
        "🧠 AI Explanation",
        "🔄 Side-by-Side",
        "🎨 Colored Diff"
    ])

    # ---------------- OVERVIEW ----------------
    with tabs[0]:

        st.markdown("## 📊 Code Health Overview")

        col1, col2, col3 = st.columns(3)

        col1.metric("Original Score", original_score)

        if "new_score" in st.session_state:
            diff = st.session_state.new_score - original_score
            col2.metric("Improvement", diff)
            col3.metric("After Score", st.session_state.new_score)
        else:
            col2.metric("Improvement", 0)
            col3.metric("After Score", "-")

        st.markdown("---")

        static_data = analyze_static(code)
        security = scan_security(code)

        colA, colB, colC = st.columns(3)

        colA.metric("Avg Complexity", round(static_data["avg_complexity"], 2))
        colB.metric("Maintainability", round(static_data["maintainability"], 2))
        colC.metric("Security Issues", security)

        if "bug_report" in st.session_state:
            st.success("🐞 Bug Analysis Completed")

    # ---------------- BUG DETECTION ----------------
    with tabs[1]:

        if st.button("🔍 Detect Bugs"):
            with st.spinner("Analyzing for bugs..."):
                bug_report = ai_bug_detection(code)

            st.session_state.bug_report = bug_report
            st.rerun()

        if "bug_report" in st.session_state:
            st.markdown(st.session_state.bug_report)

    # ---------------- AI REFACTOR ----------------
    with tabs[2]:

        if st.button("Generate AI Refactor"):

            with st.spinner("Refactoring with AI..."):
                explanation, refactored = ai_refactor(code)

            refactored = format_code(refactored)

            valid, error = is_valid_python(refactored)

            if not valid:
                st.warning("⚠️ AI generated invalid code. Attempting auto-fix...")

                fixed_code = ai_fix_syntax(refactored)
                fixed_valid, fixed_error = is_valid_python(fixed_code)

                if fixed_valid:
                    st.success("✅ Syntax auto-corrected successfully!")
                    refactored = fixed_code
                else:
                    st.error("❌ Auto-fix failed.")
                    st.code(refactored, language="python")
                    st.error(f"Syntax Error: {fixed_error}")
                    st.stop()

            # Save refactored code
            st.session_state.refactored = refactored
            st.session_state.explanation = explanation

            # Recalculate score
            new_static = analyze_static(refactored)
            new_security = scan_security(refactored)
            new_score = calculate_score(new_static, new_security)

            st.session_state.new_score = new_score

            # Update history
            st.session_state.history.append({
                "before": original_score,
                "after": new_score
            })

            st.rerun()

        if "refactored" in st.session_state:
            col1, col2 = st.columns(2)
            col1.metric("Before", original_score)
            col2.metric("After", st.session_state.get("new_score", 0))
            st.code(st.session_state.refactored, language="python")

    # ---------------- AI EXPLANATION ----------------
    with tabs[3]:
        if "explanation" in st.session_state:
            st.markdown(st.session_state.explanation)
        else:
            st.info("Generate refactor first.")

    # ---------------- SIDE BY SIDE ----------------
    with tabs[4]:
        if "refactored" in st.session_state:
            col1, col2 = st.columns(2)
            col1.code(code, language="python")
            col2.code(st.session_state.refactored, language="python")

    # ---------------- COLORED DIFF ----------------
    with tabs[5]:
        if "refactored" in st.session_state:
            
            st.markdown("### 🎨 Code Differences")
            
            diff = difflib.ndiff(
                code.splitlines(),
                st.session_state.refactored.splitlines()
            )
            
            for line in diff:
                if line.startswith("+ "):
                    
                    st.markdown(
                        f"""
                        
                        <div style="
                           background-color:#E6FFFA;
                           padding:6px 10px;
                           border-left:4px solid #10B981;
                           font-family:monospace;
                           font-size:14px;
                           border-radius:6px;
                           margin-bottom:4px;">
                           {line}
                        </div>
                        """,
                        
                        unsafe_allow_html=True
                    )
                    
                elif line.startswith("- "):
                    st.markdown(
                    f"""
                    <div style="
                        background-color:#FEF2F2;
                        padding:6px 10px;
                        border-left:4px solid #EF4444;
                        font-family:monospace;
                        font-size:14px;
                        border-radius:6px;
                        margin-bottom:4px;">
                        {line}
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                else:
                    st.markdown(
                        f"""
                    <div style="
                        padding:4px 10px;
                        font-family:monospace;
                        font-size:14px;
                        color:#6B7280;">
                        {line}
                    </div>
                    """,
                    unsafe_allow_html=True
                )