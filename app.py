import streamlit as st
import google.generativeai as genai
from pypdf import PdfReader
from docx import Document
import io
import os
from dotenv import load_dotenv

load_dotenv()
# --- Configuration ---
# Configure your Gemini API key
# It's highly recommended to use environment variables for API keys in real applications.
# For this local demo, you can directly paste it, but for a publicly deployed app, NEVER do this.
# Example: st.secrets["GEMINI_API_KEY"] if deployed on Streamlit Cloud
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")  # Recommended: set this in your system environment variables
if not GEMINI_API_KEY:
    st.error("Gemini API Key not found. Please set the GEMINI_API_KEY environment variable or hardcode it for local testing.")
    st.stop()

genai.configure(api_key=GEMINI_API_KEY)

# --- Helper Functions for Text Extraction ---
def extract_text_from_pdf(uploaded_file):
    """Extracts text from a PDF file."""
    reader = PdfReader(uploaded_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text

def extract_text_from_docx(uploaded_file):
    """Extracts text from a DOCX file."""
    doc = Document(uploaded_file)
    text = ""
    for paragraph in doc.paragraphs:
        text += paragraph.text + "\n"
    return text

def get_text_from_uploaded_file(uploaded_file):
    """Determines file type and extracts text."""
    if uploaded_file.type == "application/pdf":
        return extract_text_from_pdf(uploaded_file)
    elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        return extract_text_from_docx(uploaded_file)
    else:
        st.error("Unsupported file type. Please upload a PDF or DOCX file.")
        return None

# --- Gemini Interaction Function ---
def get_gemini_response(prompt_text):
    """Sends prompt to Gemini and returns response."""
    try:
        model = genai.GenerativeModel('gemini-2.0-flash') # Using gemini-pro for text tasks
        response = model.generate_content(prompt_text)
        return response.text
    except Exception as e:
        st.error(f"Error communicating with Gemini API: {e}. Please try again later or check your API key/rate limits.")
        return None

# --- Streamlit UI ---
st.set_page_config(page_title="Resume-to-Role AI Matchmaker 🤖", layout="wide")

st.title("AI-Powered Resume-to-Role Matchmaker 🚀")
st.markdown("""
Upload your resume and paste a job description. Our AI will analyze your profile,
provide an ATS-friendly score, suggest relevant roles, estimate salary ranges,
and offer actionable improvement tips!
""")

st.divider()

# Input Columns
col1, col2 = st.columns(2)

with col1:
    st.header("Your Resume 📄")
    uploaded_resume = st.file_uploader(
        "Upload your resume (PDF or DOCX)",
        type=["pdf", "docx"],
        help="Please upload a single resume file."
    )
    resume_text = None
    if uploaded_resume:
        with st.spinner("Extracting text from resume..."):
            resume_text = get_text_from_uploaded_file(uploaded_resume)
            if resume_text:
                st.success("Resume text extracted!")
                # Optional: display extracted text for debugging/confirmation
                # with st.expander("View Extracted Resume Text"):
                #     st.text(resume_text[:2000] + "..." if len(resume_text) > 2000 else resume_text)
            else:
                st.error("Could not extract text from resume.")

with col2:
    st.header("Target Job Description 💼")
    job_description_text = st.text_area(
        "Paste the full job description here",
        height=300,
        placeholder="Paste the job description from LinkedIn, Naukri, company website, etc."
    )

st.divider()

if st.button("Analyze & Match! ✨"):
    if not resume_text:
        st.warning("Please upload your resume first.")
    elif not job_description_text.strip():
        st.warning("Please paste a job description.")
    else:
        with st.spinner("Analyzing resume and job description with AI... This might take a moment."):
            # --- Prompt for Comprehensive Analysis ---
            full_analysis_prompt = f"""
            You are an expert career advisor and resume analyst. Your task is to analyze a candidate's resume and a target job description, then provide comprehensive, actionable feedback.

            **Candidate Resume:**
            ```
            {resume_text}
            ```

            **Target Job Description:**
            ```
            {job_description_text}
            ```

            Please provide the following structured analysis:

            ## Resume ATS Friendliness Score
            Provide a score from 0-100 indicating how ATS-friendly the resume is. Also, list 3-5 specific actionable suggestions to improve its ATS compatibility (e.g., keyword optimization, formatting issues, standard sections).

            ## Best Fit Roles & Estimated Salary Range
            Based *only* on the resume, suggest 3-5 typical job roles (e.g., "Junior Data Analyst," "Software Development Engineer") that the candidate appears to be a strong fit for. For each role, provide an *estimated* average annual market salary range in INR (Indian Rupees) in a major Indian city (e.g., Bengaluru, Mumbai, Delhi), along with the key skills from the resume that align with that role. *Acknowledge that these are general estimates based on training data and not real-time market data.*

            ## Resume-Job Match Analysis
            Compare the resume against the job description.
            1.  **Match Score:** Provide a percentage match score (0-100%) indicating overall alignment.
            2.  **Matching Skills:** List 5-10 key skills present in both the resume and the job description.
            3.  **Missing/Weak Skills:** List 3-5 crucial skills from the job description that are either missing from the resume or weakly demonstrated.
            4.  **Tailoring Suggestions:** Provide 3-5 specific advice points on how the candidate can rephrase or reorder parts of their *current* resume to better highlight their fit for *this specific job posting*. Include examples of rephrasing bullet points to quantify achievements.

            ## Resume Improvement for Future Roles
            Beyond the current job, suggest 2-3 minimal *additional skills* (specific technologies, soft skills, or certifications) that would significantly broaden the candidate's opportunities or make them ready for more advanced roles. For each, explain its importance and suggest a high-level learning approach (e.g., "online course," "personal project," "certification").

            ## Suggested Resume Ordering
            Provide an optimal, recruiter-friendly ordering of resume sections based on the candidate's profile strength (e.g., "Contact Info -> Summary -> Skills -> Experience -> Education"). Explain why this order is optimal for *this* candidate.

            ---
            Please ensure all outputs are clear, concise, and actionable. Use Markdown for formatting, including headings, bullet points, and bold text for readability.
            """

            analysis_result = get_gemini_response(full_analysis_prompt)

            if analysis_result:
                st.success("Analysis Complete!")
                st.markdown(analysis_result)
            else:
                st.error("Failed to get analysis from AI. Please check the logs above for errors.")

st.divider()
st.caption("Developed with Streamlit and Google Gemini API. For personal use and portfolio demonstration. Salary estimates are AI-generated and not real-time market data.")