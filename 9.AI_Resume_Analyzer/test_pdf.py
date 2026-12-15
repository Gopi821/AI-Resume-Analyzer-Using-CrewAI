
from tools.pdf_reader import extract_resume_text

with open("C:\\Users\\Gopi Reddy\\Downloads\\GOPI PINGALI.pdf", "rb") as file:
    text = extract_resume_text(file)

print("\n========== EXTRACTED RESUME ==========\n")
print(text)
