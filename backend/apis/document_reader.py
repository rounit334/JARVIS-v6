import os
import sys
sys.path.append("E:/JARVIS")
import pdfplumber
import PyPDF2
from backend.ai.groq_brain import ask_jarvis
from dotenv import load_dotenv

load_dotenv("config/.env")

def read_pdf(file_path):
    try:
        text = ""
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""

        if not text:
            return "Could not extract text from PDF Sir!"

        # Limit text to avoid token overflow
        text = text[:3000]
        return text

    except Exception as e:
        return f"PDF reading error Sir! {str(e)}"

def summarize_pdf(file_path):
    try:
        text = read_pdf(file_path)
        if "error" in text.lower():
            return text

        # Ask JARVIS to summarize
        prompt = f"Please summarize this document in 3-4 sentences Sir: {text}"
        summary = ask_jarvis(prompt)
        return f"Here is the summary Sir! {summary}"

    except Exception as e:
        return f"Summary error Sir! {str(e)}"

def extract_key_points(file_path):
    try:
        text = read_pdf(file_path)
        if "error" in text.lower():
            return text

        prompt = f"Extract 5 key points from this document: {text}"
        key_points = ask_jarvis(prompt)
        return f"Key points Sir! {key_points}"

    except Exception as e:
        return f"Key points error Sir! {str(e)}"

def read_text_file(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read()[:3000]

        prompt = f"Summarize this text: {text}"
        summary = ask_jarvis(prompt)
        return f"Here is the summary Sir! {summary}"

    except Exception as e:
        return f"Text file error Sir! {str(e)}"

# Test
if __name__ == "__main__":
    print("Testing Document Reader...")
    print("Document reader ready Sir!")