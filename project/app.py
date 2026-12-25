# project/app.py  (Day 13) - run:  streamlit run project/app.py   (opens http://localhost:8501)
import streamlit as st
from search import search

MIN_SCORE = 0.30
st.set_page_config(page_title="Campus FAQ bot")
st.title("Campus FAQ bot")
st.caption("Ask anything about college. Answers come only from our FAQ.")

q = st.text_input("Your question")
if q:
    hits = search(q, k=3)
    ans, src, score = hits[0]
    if score < MIN_SCORE:
        st.warning("I do not know. Please ask the office.")
    else:
        st.success(ans)
        st.write(f"Source: \"{src}\" (score {score:.2f})")
    with st.expander("Other close answers"):
        for a, s, sc in hits[1:]:
            st.write(f"{sc:.2f}  {s}")
