import streamlit as st

from notice_parser import analyze_notice

st.set_page_config(page_title="NoticeIQ", layout="centered")

st.title("NoticeIQ")
st.write("Find possible deadlines, eligibility requirements, and actions in a notice.")

notice = st.text_area(
    "Paste the notice text",
    height=250,
    placeholder="Paste the notice here...",
)

if st.button("Analyze notice"):
    if not notice.strip():
        st.warning("Paste some notice text first.")
    else:
        results = analyze_notice(notice)
        displayed_sentences = {}
        for heading, matches in results.items():
            st.subheader(heading)
            if matches:
                for sentence in matches:
                    key = sentence.casefold()
                    if key in displayed_sentences:
                        st.caption(
                            f"Same sentence already shown under "
                            f"{displayed_sentences[key]}."
                        )
                    else:
                        st.write(f"- {sentence}")
                        displayed_sentences[key] = heading
            else:
                st.write("No matching sentences found.")
