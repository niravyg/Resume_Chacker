from pypdf import PdfReader
from docx import Document

# function to extract text from pdf
def extract_text_from_pdf(file):
    #open the uploaded pdf
    reader = PdfReader(file)
    
    # create text empty variable that handels all the text
    text = ""
    
    # for loop to extract text from pdf using pages.
    for page in reader.pages:
        
        # store extracted text of page in page_text.
        page_text = page.extract_text() or ""
        # add the page_text on text variable.
        text += page_text + "\n"
        
    return text

# function to extract text from the docx
def extract_text_from_docx(file):
    # open the uploaded docx
    document = Document(file)
    
    # create text empty variable that handels all the text
    text = ""
    
    # for loop to extract text from the docx using paragraph.
    for paragraph in document.paragraphs:
        text += paragraph.text + "\n"
    return text