import pdfplumber
import docx

def extract_text_from_pdf(file):
    
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text

def extract_text_from_docx(file):
    
    document = docx.Document(file)
    text = "\n".join([para.text for para in document.paragraphs])
    return text

def extract_resume_text(uploaded_file):
    
    filename = uploaded_file.name.lower()

    if filename.endswith(".pdf"):
        raw_text = extract_text_from_pdf(uploaded_file)
    elif filename.endswith(".docx"):
        raw_text = extract_text_from_docx(uploaded_file)
    else:
        raise ValueError("Unsupported file type. Please upload a PDF or DOCX.")

    return raw_text.lower()