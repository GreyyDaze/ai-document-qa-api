"""
Brain Storming Done:
Case Handled: Just plain text docs and txt files for now.

Steps:
- list and save all the files in the docs folder
- list for to save clean data declare
- run a loop:
    - check file extension 
    - base on file extension and pass to appriopriate parser
    - result from the parser pass to the cleaner
    - save to the list
- print the clean list.

Learned:
- Parser -> preserve strucutre
- Clearer:
    - normalize into clean paragraph and remove grabage token as it costs money and fills up the context window faster
    - base on usecase sometimes preserving structure is needed for better retrieval (later deep dive)

self reflection:
- modular code is good and cleaner but it must justify its need.

issue fix:
- checking extension using in keyword is bug (bug: check if it exits anywhere in string) use suffix from path
- unsupported file type must be handled in else
- function must be defined before the use.
- return none on error and check for none 
"""

from docx import Document
from pathlib import Path

# function
# read file as string, structure preserve automatically
def txt_parser(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            raw_text = file.read()
            return raw_text
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found. \n")
        return None

# read file as list, convert into a string by using new line char preserve structure
def docx_parser(file_path):
    try:
        doc = Document(file_path)
        raw_text = [para.text for para in doc.paragraphs]
        return "\n".join(raw_text)
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found. \n")
        return None

    
def raw_text_cleaner(raw_text):
    txt_processing_1 = raw_text.strip().replace("\n", " ")
    final_txt_processing = " ".join(txt_processing_1.split())
    return final_txt_processing


# step1: list of string of file path by loop through the docs folder
files = [str(f) for f in Path("docs").iterdir()]
print(f"\nFiles in docs: {files}\n")


# step 2 and 3: declared a list and run a loop for file extension check and parser and cleaning of file
cleaned_text_list = []
for f in files:
    extension = Path(f).suffix

    if extension == ".txt":
        parsered_text = txt_parser(f)
    elif extension == ".docx":
        parsered_text = docx_parser(f)
    else: 
        print(f"Unsuppoted file type. Skipping file.\n")
        continue

    if parsered_text is None or parsered_text.strip() == "":
        print(f"{f} is empty. Cannot be processed. File skipped.\n")
        continue

    cleaned_text = raw_text_cleaner(parsered_text)
    cleaned_text_list.append(cleaned_text)

# step 4: print list
if cleaned_text_list != []:
    print(f"All the cleaned text from the docs folder:\n\n {cleaned_text_list}\n")





