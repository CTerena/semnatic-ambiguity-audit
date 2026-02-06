import streamlit as st

from src.semantic_audit import get_semantic_audit


def _inject_custom_css() -> None:
    st.markdown(
        """
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;600;800&family=Manrope:wght@400;600;700&display=swap');

            :root {
                --bg-deep: #07111e;
                --bg-glass: rgba(10, 22, 41, 0.68);
                --line-neon: #2af0ff;
                --line-mint: #35ffc5;
                --text-main: #eaf6ff;
                --text-sub: #8db0c9;
                --alert: #ff5b7a;
            }

            .stApp {
                background:
                    radial-gradient(circle at 15% 20%, rgba(42, 240, 255, 0.15) 0%, transparent 45%),
                    radial-gradient(circle at 85% 10%, rgba(53, 255, 197, 0.14) 0%, transparent 40%),
                    radial-gradient(circle at 50% 95%, rgba(35, 110, 255, 0.20) 0%, transparent 50%),
                    linear-gradient(130deg, #040b15 0%, #08182d 52%, #06111c 100%);
                color: var(--text-main);
                font-family: 'Manrope', sans-serif;
            }

            .block-container {
                padding-top: 0.5rem;
                max-width: 1120px;
            }

            .hero {
                border: 1px solid rgba(53, 255, 197, 0.25);
                background: linear-gradient(145deg, rgba(9, 26, 43, 0.84), rgba(6, 20, 35, 0.70));
                box-shadow: 0 0 24px rgba(42, 240, 255, 0.18), inset 0 0 30px rgba(53, 255, 197, 0.06);
                border-radius: 20px;
                padding: 1.2rem 1.35rem 1rem 1.35rem;
                margin-bottom: 1rem;
                backdrop-filter: blur(4px);
                animation: enter 900ms ease-out;
            }

            .hero h1 {
                margin: 0;
                font-family: 'Orbitron', sans-serif;
                font-size: 1.45rem;
                letter-spacing: 0.06em;
                color: #d8f8ff;
                text-transform: uppercase;
            }

            .hero p {
                margin: 0.55rem 0 0;
                color: var(--text-sub);
                font-size: 0.96rem;
            }

            .panel {
                border: 1px solid rgba(42, 240, 255, 0.25);
                border-radius: 16px;
                padding: 1rem;
                margin-top: 0.7rem;
                background: var(--bg-glass);
                box-shadow: inset 0 0 16px rgba(42, 240, 255, 0.08);
                animation: enter 600ms ease-out;
            }

            .metric-card {
                border: 1px solid rgba(53, 255, 197, 0.28);
                border-radius: 14px;
                background: rgba(9, 22, 39, 0.75);
                padding: 0.8rem 0.9rem;
                box-shadow: 0 0 16px rgba(53, 255, 197, 0.08);
            }

            .metric-title {
                color: var(--text-sub);
                font-size: 0.82rem;
                letter-spacing: 0.03em;
                text-transform: uppercase;
            }

            .metric-value {
                font-family: 'Orbitron', sans-serif;
                color: var(--text-main);
                font-size: 1.45rem;
                margin-top: 0.3rem;
            }

            .risk-bar-wrap {
                width: 100%;
                background: rgba(255, 255, 255, 0.08);
                border-radius: 999px;
                height: 10px;
                margin-top: 0.4rem;
                overflow: hidden;
            }

            .risk-bar-fill {
                height: 100%;
                border-radius: 999px;
                background: linear-gradient(90deg, #35ffc5 0%, #2af0ff 40%, #ff5b7a 100%);
                box-shadow: 0 0 10px rgba(42, 240, 255, 0.8);
            }

            .list-label {
                font-family: 'Orbitron', sans-serif;
                letter-spacing: 0.04em;
                color: #c7f4ff;
                font-size: 0.9rem;
                margin-bottom: 0.45rem;
            }

            .neon-tag {
                display: inline-block;
                padding: 0.26rem 0.6rem;
                margin: 0.16rem 0.24rem 0.16rem 0;
                border-radius: 999px;
                border: 1px solid rgba(42, 240, 255, 0.4);
                color: #d8f8ff;
                background: rgba(42, 240, 255, 0.12);
                font-size: 0.8rem;
            }

            .stTextArea textarea {
                border: 1px solid rgba(42, 240, 255, 0.35) !important;
                border-radius: 12px !important;
                background: rgba(6, 18, 32, 0.8) !important;
                color: #eaf6ff !important;
                font-family: 'Manrope', sans-serif !important;
            }

            .stButton > button {
                border: 1px solid rgba(53, 255, 197, 0.55);
                border-radius: 12px;
                color: #00131f;
                font-weight: 700;
                letter-spacing: 0.03em;
                background: linear-gradient(90deg, #35ffc5, #2af0ff);
                box-shadow: 0 0 18px rgba(42, 240, 255, 0.4);
                transition: transform .2s ease, box-shadow .2s ease;
            }

            .stButton > button:hover {
                transform: translateY(-1px);
                box-shadow: 0 0 24px rgba(42, 240, 255, 0.65);
            }

            @keyframes enter {
                from { opacity: 0; transform: translateY(8px); }
                to { opacity: 1; transform: translateY(0); }
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def main() -> None:
    st.set_page_config(page_title="Truemarkets Risk Semantic Audit", page_icon="📡", layout="wide")
    _inject_custom_css()

    st.markdown(
        """
        <section class="hero">
            <h1>TRUEMARKETS · RISK SCORING & SEMANTIC AUDIT TERMINAL</h1>
            <p>
                Detect non-binding semantics in event definitions, quantify settlement-dispute risk,
                and generate stronger, verifiable wording recommendations automatically.
            </p>
        </section>
        """,
        unsafe_allow_html=True,
    )

    default_text = (
        "If major platforms show significant abnormal volatility in the near term, "
        "the market will enter manual review as soon as possible, and if needed, "
        "official sources will be used to decide whether liquidation should be triggered."
    )

    event_description = st.text_area(
        "Enter the event description to audit",
        value=default_text,
        height=160,
        placeholder="Include event definition, trigger condition, data source, and time boundary...",
    )

    if st.button("Run Semantic Audit", use_container_width=True):
        result = get_semantic_audit(event_description)

        st.markdown('<section class="panel">', unsafe_allow_html=True)
        c1, c2, c3 = st.columns(3)

        with c1:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-title">Risk Score</div>
                    <div class="metric-value">{result['risk_score']}/100</div>
                    <div class="risk-bar-wrap"><div class="risk-bar-fill" style="width:{result['risk_score']}%"></div></div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with c2:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-title">Risk Level</div>
                    <div class="metric-value">{result['risk_level']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with c3:
            dim_count = len(result["affected_dimensions"])
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-title">Impacted Dimensions</div>
                    <div class="metric-value">{dim_count}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown("</section>", unsafe_allow_html=True)

        left, right = st.columns(2)
        with left:
            st.markdown('<section class="panel">', unsafe_allow_html=True)
            st.markdown('<div class="list-label">Impacted Fund-Safety Dimensions</div>', unsafe_allow_html=True)
            for dim in result["affected_dimensions"]:
                st.markdown(f'<span class="neon-tag">{dim}</span>', unsafe_allow_html=True)
            st.markdown('<div class="list-label" style="margin-top:0.8rem;">Non-Binding Semantic Signals</div>', unsafe_allow_html=True)
            for signal in result["non_binding_signals"]:
                st.write(f"- {signal}")
            st.markdown("</section>", unsafe_allow_html=True)

        with right:
            st.markdown('<section class="panel">', unsafe_allow_html=True)
            st.markdown('<div class="list-label">Strong-Binding Rewrite Suggestions</div>', unsafe_allow_html=True)
            for idx, item in enumerate(result["rewrite_suggestions"], start=1):
                st.write(f"{idx}. {item}")
            st.markdown('<div class="list-label" style="margin-top:0.8rem;">Strong-Binding Template</div>', unsafe_allow_html=True)
            st.code(result["strong_binding_template"], language="text")
            st.markdown("</section>", unsafe_allow_html=True)


if __name__ == "__main__":
    main()
