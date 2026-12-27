import re
from .stop_words import STOP_WORDS

# Common words that are not useful for matching skills


def extract_keyword(text):
    """
    Extract meaningful unique words from text.
    """

    words = re.findall(r'\b[a-zA-Z0-9+#.]+\b',text.lower())

    keywords = set()

    for word in words:
        if len(word) > 2 and word not in STOP_WORDS:
            keywords.add(word)
    return keywords

def calculate_match(resume_text, job_description):

    resume_keywords = extract_keyword(resume_text)

    job_keywords = extract_keyword(job_description)

    #Find common keyword
    matched_keywords = resume_keywords.intersection(job_keywords)

    #Find keywords missing from resume
    missing_keywords = job_keywords.difference(resume_keywords)

    #calculate the matching percentage
    if len(job_keywords) == 0:
        score = 0
    else:
        score = (len(matched_keywords)/len(job_keywords)) * 100

    return{
        "score":round(score,2),
        "matched_keywords":sorted(matched_keywords),
        "missing_keywords":sorted(missing_keywords)
    }
