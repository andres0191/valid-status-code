# 🔗 Excel Link Status Checker

This Python script verifies the **HTTP status (200, 404, 500, etc.)** of a list of URLs stored in an Excel file and generates a new Excel file with the results.  
It’s perfect for website audits, cleaning outdated databases, or verifying bulk links.

---

## 🚀 Features

- Reads URLs automatically from an Excel file (`enlaces.xlsx`).
- Checks each link’s **HTTP status** (valid, broken, or error).
- Displays a real-time progress bar with `tqdm`.
- Exports results to a new Excel file (`resultado_links.xlsx`).
- Uses `requests.head()` for fast and lightweight verification.

---

## 🧠 Technologies Used

- **Python 3**
- **pandas** → to read and write Excel files  
- **requests** → to check HTTP response codes  
- **tqdm** → to show the progress bar in real time  

---

## ⚙️ Installation and Usage

1. **Clone the repository**
   ```bash
   git clone https://github.com/andres0191/excel-link-checker.git
Navigate to the project directory

bash
cd excel-link-checker
Install the dependencies

bash
pip install pandas requests tqdm openpyxl
Prepare your Excel file

The file should be named enlaces.xlsx (or you can edit the filename in the code).

It must include a column named URL containing the links to check.

Run the script

bash
python verificar_links.py
View your results

A new file called resultado_links.xlsx will be created.

It will include a new column called Status, showing the HTTP status code of each URL.

🧩 Example Output
URL	Status
https://example.com	200
https://nonexistent-site.com/test	Error
https://github.com	200
https://page404.com	404

⚡ Notes
200 → The link is active and reachable.

404 / 500 → The link is broken or returns an error.

Error → The URL is invalid or the server did not respond.

🧾 File Structure
perl
Copiar código
excel-link-checker/
│
├── verificar_links.py       # Main script
├── enlaces.xlsx             # Input file (must contain a 'URL' column)
├── resultado_links.xlsx      # Output file generated after verification
└── README.md



📄 License

This project is open-source and available under the MIT License.

👨‍💻 Author: [Andrés Felipe Garcia Rendon](https://linkedin.com/in/anfegar)

📂 GitHub: [GitHub @andres0191](https://github.com/andres0191)

✉️ Email: [email ](mailto:felipe.garcia0191@gmail.com)