# 🎓 DSCE Endsem Results Scraper

A fast, multithreaded Python script to fetch and extract end-semester results from the **Dayananda Sagar College of Engineering (DSCE)** results portal. The script downloads each student's result PDF in memory, extracts the **USN**, **student name**, and **SGPA**, and exports everything to a CSV file while preserving the input order.

All collected results are also maintained manually in this Google Sheet:

https://docs.google.com/spreadsheets/d/1MTksbym9aa_wJwb9xKR9dseOHTrqTFiJHfzp3wT-UBY/edit?usp=sharing

---

# ✨ Features

* 🚀 Fetches results for multiple students simultaneously using **20 worker threads**.
* 📥 Downloads PDFs directly into memory (no PDF files are saved locally).
* 🧾 Extracts:

  * USN / Roll Number
  * Student Name
  * SGPA
* 📊 Exports results to a CSV file.
* 📋 Preserves the same order as the USNs listed in `roll.txt`.
* 📈 Displays a progress bar while processing.

---

# 📄 Input

Create a file named `roll.txt` in the project directory.

Example:

```text
1DS23CS001
1DS23CS002
1DS23CS003
...
```

Each line should contain one valid USN.

---

# 📦 Requirements

Install the required packages:

```bash
pip install requests PyPDF2 tqdm
```

---

# ▶️ How to Run

After creating `roll.txt`, execute:

```bash
python main.py
```

The script will:

1. Read all USNs from `roll.txt`.
2. Download each student's result PDF.
3. Extract:

   * USN / Roll Number
   * Student Name
   * SGPA
4. Display a progress bar while processing.
5. Save the extracted data into:

```text
exam_results_sem5.csv
```

---

# 📁 Output

The generated CSV file:

```text
exam_results_sem5.csv
```

Contains the following columns:

| USN / Roll No | Name of the Student | SGPA |
| ------------- | ------------------- | ---- |

Example:

| USN / Roll No | Name of the Student | SGPA |
| ------------- | ------------------- | ---- |
| 1DS23CS001    | John Doe            | 9.21 |
| 1DS23CS002    | Jane Smith          | 8.87 |

---

# ⚙️ Configuration

The script currently uses:

* **20 concurrent worker threads**
* **10-second request timeout**
* Results are fetched from the DSCE BIRT report server.

These values can be modified directly in `main.py` if needed.

---

# ⚠️ Disclaimer

* This project accesses publicly available result PDFs hosted on the DSCE results server.
* It is intended for educational, academic, and personal use only.
* The script depends on the current structure of the DSCE result PDFs and the availability of the results server.
* If the server URL, report format, or PDF layout changes, the script may require updates.

---

Happy scraping! 🚀
