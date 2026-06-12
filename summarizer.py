"""
Module for extracting text from PDFs and generating summaries using AI.
"""
from groq import Groq
from config import GROQ_API_KEY
import fitz

client = Groq(api_key=GROQ_API_KEY)


def extract_pdf_text(pdf_path):
    """
    Extract text from the first few pages of a PDF file.
    """

    try:

        doc = fitz.open(pdf_path)

        text = ""

        for page in doc[:5]:   # read first 5 pages
            text += page.get_text()

        return text

    except Exception as e:

        print("PDF reading failed:", e)

        return ""


def summarize(text, pdf_path=None):
    """
    Generate a research summary using the Groq API.
    
    Args:
        text (str): Initial summary or abstract text.
        pdf_path (str, optional): Path to the PDF file for more context.
        
    Returns:
        str: The generated summary.
    """

    try:

        if pdf_path:

            pdf_text = extract_pdf_text(pdf_path)

            text = text + "\n\n" + pdf_text

        if not text or text.strip() == "":
            return "No content available to summarize."

        prompt = f"""
Analyze this research paper and provide:

1. Short overview
2. Key methodology used
3. Main contributions
4. Important results

Paper content:
{text[:4000]}
"""

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content

    except Exception as e:

        print("Summarization failed:", e)

        return text[:500] if text else "Summary unavailable"