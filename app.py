import streamlit as st
from summarizer import generate_summary

# Page configuration
st.set_page_config(
    page_title="SummarizeAI",
    page_icon="📝",
    layout="wide"
)

# Application header
st.title("📝 SummarizeAI")
st.caption("Read Less. Understand More.")

st.write(
    "Transform lengthy articles, study notes and reports "
    "into clear and concise summaries using AI."
)

st.divider()

# Sidebar configuration
with st.sidebar:

    st.header("⚙️ Summary Settings")

    summary_length = st.selectbox(
        "Summary Length",
        ["Short", "Medium", "Detailed"]
    )

    summary_format = st.radio(
        "Summary Format",
        ["Paragraph", "Bullet Points"]
    )

    language = st.selectbox(
        "Output Language",
        ["English", "Hindi", "Gujarati"]
    )

    st.divider()

    st.subheader("About")

    st.info(
        "SummarizeAI is powered by LangChain "
        "and the Llama 3.2 local language model."
    )

# Initialize session state
if "summary" not in st.session_state:
    st.session_state.summary = ""

# Main input and output sections
col1, col2 = st.columns(2)

with col1:

    st.subheader("📄 Original Text")

    text = st.text_area(
        "Enter your text",
        placeholder="Paste your article, notes or report here...",
        height=350,
        label_visibility="collapsed"
    )

    generate_button = st.button(
        "✨ Generate Summary",
        type="primary",
        use_container_width=True
    )

    if generate_button:

        st.session_state.summary = ""

        if not text.strip():

            st.warning("Please enter some text.")

        else:

            try:

                with st.spinner("Generating your summary..."):

                    result = generate_summary(
                        text=text,
                        summary_length=summary_length,
                        summary_format=summary_format,
                        language=language
                    )

                    if result.strip():
                        st.session_state.summary = result
                    else:
                        st.warning("The model returned an empty summary.")

            except Exception as e:

                st.error(f"Error generating summary: {e}")

with col2:

    st.subheader("📋 Generated Summary")

    if st.session_state.summary:

        st.success("Summary generated successfully!")

        with st.container(border=True):

            st.markdown(st.session_state.summary)

        st.download_button(
            label="📥 Download Summary",
            data=st.session_state.summary,
            file_name="summary.txt",
            mime="text/plain",
            use_container_width=True
        )

    else:

        st.info(
            "Your generated summary will appear here."
        )

# Footer
st.divider()

st.caption(
    "Built with Python, LangChain, Ollama and Streamlit"
)