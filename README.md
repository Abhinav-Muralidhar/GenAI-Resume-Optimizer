# Rolematchr - A GenAI Resume Optimizer 🤖

This project showcases a seamless integration of Streamlit and Google Gemini API to analyze resumes, compare them with target job descriptions, and provide actionable career insights. Users can receive ATS-friendliness scores, tailored role suggestions, estimated salary ranges, and practical resume improvement tips.

⚠️ Note: This is a portfolio/demo project and not intended for production use.

## 🎯 Demo
**Try it live :** [RoleMatchr](https://rolematchr.streamlit.app)

--- 

## 🚀 How to use?
- Upload your resume (PDF or DOCX) and paste a job description.  
- AI analyzes your resume and provides:  
  - ATS (Applicant Tracking System) compatibility score  
  - Role match suggestions  
  - Estimated salary ranges  
  - Tailored improvement recommendations  
- Simple interactive UI built with **Streamlit**.  

---

## 🛠️ Tech Stack
- **Frontend / App:** Streamlit  
- **AI / Generative Model:** Gemini API (`gemini-2.0-flash`)  
- **File Handling:** PyPDF2, python-docx  
- **Python Libraries:** dotenv, streamlit  

---

## 📂 Getting Started (Local)
### 1. Clone the repository:
```bash
git clone https://github.com/Abhinav-Muralidhar/Rolematchr.git
cd Rolematchr
```
### 2. Create a virtual environment and install dependencies:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

pip install -r requirements.txt
```

### 3. Set up environment variables:
```bash
# Create .env file in the project root
GEMINI_API_KEY=your_api_key_here
```

### 4. Run the Streamlit app.

```bash
streamlit run app.py
```

## ⚡ Notes

Users can upload PDFs/DOCX files and analyze resumes against job descriptions.

Estimated salary ranges and role matches are AI-generated and not real-time market data.

## 📄 License

This project is for academic and portfolio purposes only.
Use it as a reference or learning tool.
