import streamlit as st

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
        lines = [line.strip() for line in notice.splitlines() if line.strip()]
        categories = {
            "Possible deadlines": [
                "deadline", "due date", "last date", "submit by", "no later than"
            ],
            "Possible eligibility requirements": [
                "eligible", "eligibility", "qualification", "must have",
                "minimum", "criteria", "required"
            ],
            "Possible actions": [
                "apply", "submit", "register", "upload", "attend",
                "contact", "pay", "bring"
            ],
        }

        for heading, keywords in categories.items():
            matches = [
                line for line in lines
                if any(keyword in line.casefold() for keyword in keywords)
            ]

            st.subheader(heading)
            if matches:
                for line in matches:
                    st.write(f"- {line}")
            else:
                st.write("No matching lines found.")
