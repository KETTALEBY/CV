import sys
import subprocess

try:
    import PyPDF2
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "PyPDF2", "--quiet"])
    import PyPDF2

reader = PyPDF2.PdfReader('c:/Users/cem-admin/Desktop/CV/CV_Kamal_Et_Taleby.pdf')
text = '\n'.join(page.extract_text() for page in reader.pages)
print(text.encode('utf-8', 'ignore').decode('utf-8'))
