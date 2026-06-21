import streamlit as st
from research_agent import generate_report
import os

st.set_page_config(
    page_title="AI Market Research Agent",
    page_icon="📈",
    layout="wide"
)

# Sidebar
st.sidebar.title("📈 AI Market Research Agent")

st.sidebar.markdown("""
### Features

✅ Competitor Analysis

✅ Market Trends

✅ Opportunities

✅ Risk Assessment

✅ PDF Report Generation

### Tech Stack

- Python
- SerpAPI
- Hugging Face
- Qwen 2.5
- Streamlit
- ReportLab
""")

# Main Title
st.title("📈 AI Market Research Agent")
st.info(
    """
    This AI-powered Market Research Agent performs real-time market research,
    competitor analysis, trend identification, opportunity discovery, and
    generates downloadable PDF reports using Large Language Models.
    """
)

st.markdown(
    "Generate professional market research reports using AI and real-time web data."
)

company = st.text_input(
    "Enter a company name",
    placeholder="Example: OpenAI"
)

if st.button("🔍 Generate Report"):

    if company:

        try:

            with st.spinner("Researching market data and generating report..."):

                report = generate_report(company)

            st.success("✅ Research Completed!")

            st.markdown(report)

            pdf_filename = company.replace(" ", "_") + "_report.pdf"

            if os.path.exists(pdf_filename):

                with open(pdf_filename, "rb") as pdf_file:

                    st.download_button(
                        label="📄 Download PDF Report",
                        data=pdf_file,
                        file_name=pdf_filename,
                        mime="application/pdf"
                    )

        except Exception as e:

            st.error(f"Error: {e}")

    else:

        st.warning("Please enter a company name.")

st.markdown("---")

st.caption(
    "Built using Streamlit, SerpAPI, Hugging Face, Qwen 2.5 and RAG"
)