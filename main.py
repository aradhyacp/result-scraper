import requests
import PyPDF2
import re
import csv
from io import BytesIO
from tqdm import tqdm
from concurrent.futures import ThreadPoolExecutor, as_completed

session = requests.Session()
MAX_WORKERS = 20

def extract_text_from_pdf_url(pdf_url):
    try:
        response = session.get(pdf_url, timeout=10)
        response.raise_for_status()
        pdf_stream = BytesIO(response.content)

        text = ''
        pdf_reader = PyPDF2.PdfReader(pdf_stream)
        for page in pdf_reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted

        return text
    except:
        return None

def extract_sgpa_and_student_info(pdf_text):
    sgpa_pattern = r"SGPA\s+([\d.]+)"
    name_pattern = r"Name of the Student:\s*(.*)"
    usn_pattern = r"USN \/ Roll No:\s*(.*)"

    sgpa_match = re.search(sgpa_pattern, pdf_text or "")
    name_match = re.search(name_pattern, pdf_text or "")
    usn_match = re.search(usn_pattern, pdf_text or "")

    sgpa_value = sgpa_match.group(1) if sgpa_match else None
    student_name = name_match.group(1) if name_match else None
    usn_roll = usn_match.group(1) if usn_match else None

    return usn_roll, student_name, sgpa_value


def process_roll(roll_number):
    pdf_url = f'http://14.99.184.178:8080/birt/frameset?__report=mydsi/exam/Exam_Result_Sheet_dsce.rptdesign&__format=pdf&USN={roll_number}'
    pdf_text = extract_text_from_pdf_url(pdf_url)
    if pdf_text:
        return extract_sgpa_and_student_info(pdf_text)
    return (None, None, None)


with open("roll.txt", "r") as file:
    roll_numbers = [line.strip() for line in file]

results = []

with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
    future_to_roll = {
        executor.submit(process_roll, roll): roll
        for roll in roll_numbers
    }

    results_dict = {}

    for future in tqdm(as_completed(future_to_roll),
                       total=len(future_to_roll),
                       desc="Processing",
                       unit="student"):
    
        roll = future_to_roll[future]
        results_dict[roll] = future.result()
    
ordered_results = [results_dict[roll] for roll in roll_numbers]

with open("exam_results_sem5.csv", "w", newline='') as csvfile:
    csv_writer = csv.writer(csvfile)
    csv_writer.writerow(["USN / Roll No", "Name of the Student", "SGPA"])
    csv_writer.writerows(ordered_results)