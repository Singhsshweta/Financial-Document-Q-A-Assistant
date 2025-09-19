import streamlit as st
from qa import DocumentQA
import tempfile
import pandas as pd

st.set_page_config(page_title="Financial Doc Q&A", layout="wide")

st.title("Financial Document Q&A Assistant ")
st.markdown(
    """
Upload financial PDFs and Excel files (income statement, balance sheet, cash flow).
"""
)

if "qa" not in st.session_state:
    st.session_state.qa = DocumentQA()

with st.sidebar:
    st.header("Upload docs")
    uploaded_files = st.file_uploader("Upload PDF or Excel files", accept_multiple_files=True, type=['pdf','xlsx','xls'], help="Upload one or more financial documents")
    if st.button("Process uploaded files"):
        if not uploaded_files:
            st.warning("Please upload at least one file.")
        else:
            with st.spinner("Extracting and indexing..."):
                for f in uploaded_files:
                    st.session_state.qa.add_file(f.name, f.getvalue())
            st.success("Files processed. You can now ask questions.")

    st.markdown("---")
    st.header("Example questions")
    st.write("- What was the revenue for 2024?")
    st.write("- Show net income from the income statement.")
    st.write("- What is the cash balance on the balance sheet?")
    st.write("- Compare operating cash flow between 2023 and 2024.")

st.header("Conversation")
if "history" not in st.session_state:
    st.session_state.history = []

col1, col2 = st.columns([3,1])

with col1:
    user_q = st.text_input("Ask a question about the uploaded documents:", key="user_q")
    if st.button("Ask"):
        if not user_q.strip():
            st.warning("Type a question first.")
        else:
            answer, sources = st.session_state.qa.answer_question(user_q, top_k=3)
            st.session_state.history.append({"question": user_q, "answer": answer, "sources": sources})

with col2:
    st.write("Session controls")
    if st.button("Clear session"):
        st.session_state.clear()
        st.rerun()


st.subheader("Q&A History")
for turn in reversed(st.session_state.history):
    st.markdown(f"**Q:** {turn['question']}")
    st.markdown(f"**A:** {turn['answer']}")
    if turn['sources']:
        st.markdown("**Sources:**")
        for s in turn['sources']:
            st.markdown(f"- {s}")

st.markdown("---")
st.subheader("Indexed documents")
for meta in st.session_state.qa.get_indexed_docs():
    st.markdown(f"- **{meta['name']}** — {meta.get('type','unknown')} — {meta.get('size',0)} characters")

