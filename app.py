import streamlit as st
from modules.bert_model import BioBertClassifier
from modules.guideline_matcher import refined_guideline_match
from modules.credibility_score import credibility_score
from modules.explainer import highlight_keywords
from modules.url_reader import extract_text_from_url
from modules.pdf_reader import extract_text_from_pdf
from modules.pdf_report import generate_pdf_report
from modules.risk_level import risk_level


# ---------------- SESSION INIT FIX ---------------- #
if "analysis" not in st.session_state:
    st.session_state.analysis = None

# 🏥 App Config
st.set_page_config(page_title="Ethical Medical Misinformation Detector", page_icon="🩺", layout="wide")

# 🩺 Title
st.title("🩺 Ethical AI: Medical Misinformation Detector")
st.write("Detect medical misinformation and evaluate source credibility ethically using NLP + Credibility Scoring + Explainability.")

# 📝 Text Input
text = st.text_area("### ✏️ Enter medical claim/article text:", height=140,
                     placeholder="e.g., Drinking hot water kills the coronavirus...")

# 🌐 URL Input
st.subheader("🌐 Or paste an online article/news URL")
url_input = st.text_input("🔗 Enter URL (optional)")

# 📄 PDF Upload
st.subheader("📄 Or upload a PDF document")
pdf_file = st.file_uploader("Upload PDF", type=["pdf"])

# 📌 Source metadata inputs (optional)
st.subheader("📌 Source Details (Optional but improves credibility score)")
col1, col2 = st.columns(2)

with col1:
    peer = st.checkbox("Peer-reviewed Source")
    citation = st.checkbox("Contains citations/references")

with col2:
    journal_index = st.selectbox("Journal Index", ["none", "Q1", "Q2", "Q3", "Q4"])
    author_rep = st.slider("Author Reputation (0 = unknown, 1 = highly trusted)", 0.0, 1.0, 0.5)

# 🔍 Analyze Button
if st.button("🔎 Analyze"):
    if text.strip() == "" and url_input.strip() == "" and pdf_file is None:
        st.error("⚠ Please enter text, a URL, or upload PDF.")
    else:
        # 🌐 URL Extractor
        if url_input.strip() != "":
            extracted = extract_text_from_url(url_input)
            if extracted == "":
                st.error("❌ Could not extract text from URL. Try another link.")
                st.stop()
            text = extracted
            st.success("🌐 Text extracted from URL!")

        # 📄 PDF Extractor
        if pdf_file is not None:
            extracted = extract_text_from_pdf(pdf_file)
            if extracted == "":
                st.error("❌ Could not extract text from PDF.")
                st.stop()
            text = extracted
            st.success("📄 Text extracted from PDF!")

        st.success("🔬 Analyzing... Please wait...")

        # 🧠 Model Prediction
        classifier = BioBertClassifier()
        label, scores = classifier.predict(text)

        # 📌 Guideline Alignment
        guideline_score = refined_guideline_match(text)

        # 🔐 Credibility Score
        cred = credibility_score(
            peer_reviewed=int(peer),
            has_citations=int(citation),
            guideline_match=guideline_score,
            journal_index=journal_index,
            author_reputation=author_rep
        )

        # 📌 Save in Session State (IMPORTANT)
        st.session_state.analysis = {
            "text": text,
            "label": label,
            "scores": scores,
            "guideline_score": guideline_score,
            "cred": cred,
            "source": url_input if url_input else ("PDF Upload" if pdf_file else "Manual Input"),
            "pdf_ready": False  # <-- NEW FLAG
        }

        # 🧠 Display Results
        st.markdown(f"### 🧠 Result: **{label.upper()}**")
        st.progress(float(scores[label]))

        colA, colB, colC = st.columns(3)
        colA.metric("🤖 Model Confidence", round(scores[label], 3))
        colB.metric("📌 Guideline Alignment", guideline_score)
        colC.metric("🔐 Credibility Score", cred)
        # 🌈 Rounded Risk Badge
        badge, color = risk_level(label, scores[label], guideline_score, cred)
        st.markdown(
                 f"<div style='background-color:{color};border-radius:20px;padding:8px 15px;width:200px;text-align:center;color:white;font-weight:700;font-size:18px;margin-top:5px;'> {badge} </div>",
                 unsafe_allow_html=True
        )


        # 🔎 Keyword Highlight (Preview Only)
        st.markdown("### 🔎 Key Medical Keywords Found")

        preview = text[:600] + ("..." if len(text) > 600 else "")
        st.markdown(highlight_keywords(preview))
        st.markdown("*(Preview only)*")

        # 📄 Full Extracted Text Viewer
        with st.expander("📄 View Full Extracted Text (Click to Expand)"):
            st.text(text)

        st.info("🧠 *Highlighted keywords indicate medically significant terms used for semantic and credibility evaluation.*")

# ---------------- 📥 PDF DOWNLOAD ALWAYS BELOW ---------------- #
if st.session_state.analysis:
    data = st.session_state.analysis

    # Generate PDF only once
    if not data.get("pdf_ready"):
        text_data = data["text"]
        keywords = [w.strip("`*") for w in highlight_keywords(text_data).split() if "`" in w]

        filename = generate_pdf_report(
            text=text_data,
            label=data["label"],
            confidence=data["scores"][data["label"]],
            guideline_score=data["guideline_score"],
            credibility=data["cred"],
            keywords=keywords,
            source=data["source"]
        )

        st.session_state.analysis["pdf_file"] = filename
        st.session_state.analysis["pdf_ready"] = True

    # 🎉 Show Download Button without rerun issues
    with open(st.session_state.analysis["pdf_file"], "rb") as f:
        st.download_button(
            "📥 Click to Save Report (PDF)",
            f,
            st.session_state.analysis["pdf_file"],
            mime="application/pdf"
        )
