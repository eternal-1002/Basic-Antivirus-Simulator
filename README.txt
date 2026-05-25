==================================================
        BASIC ANTIVIRUS SIMULATOR
==================================================

Project Type:
Cybersecurity / Python Security Tool

Developed By:
Nitish

--------------------------------------------------
PROJECT OVERVIEW
--------------------------------------------------

The Basic Antivirus Simulator is a Python-based
signature scanning application designed to detect
malicious files using SHA256 hash comparison.

The program scans files inside a selected folder,
generates unique file hashes, compares them with
stored malware signatures, and automatically
detects suspicious files. Detected malware can
be quarantined to prevent further access.

This project demonstrates the fundamental working
principle of signature-based antivirus software.


--------------------------------------------------
FEATURES
--------------------------------------------------

[✓] SHA256 File Hashing
[✓] Signature-Based Malware Detection
[✓] Folder Scanning
[✓] Quarantine System
[✓] Scan Summary Report
[✓] Colored Terminal Output
[✓] Suspicious File Extension Detection
[✓] Scan Report Generation


--------------------------------------------------
TECHNOLOGIES USED
--------------------------------------------------

Programming Language:
- Python 3

Python Modules:
- os
- hashlib
- shutil
- time
- colorama


--------------------------------------------------
PROJECT STRUCTURE
--------------------------------------------------

BasicAntivirus/
│
├── scanner.py
├── signatures.txt
├── README.txt
├── scan_report.txt
│
├── test_files/
│   ├── safe.txt
│   └── virus.txt
│
└── quarantine/


--------------------------------------------------
HOW THE PROGRAM WORKS
--------------------------------------------------

1. The user enters a folder path to scan.
2. The program reads all files in the folder.
3. SHA256 hashes are generated for each file.
4. Generated hashes are compared against the
   malware signature database.
5. If a match is found:
      → Malware is detected
      → File can be quarantined
6. A scan report is generated automatically.


--------------------------------------------------
HOW TO RUN THE PROJECT
--------------------------------------------------

Step 1:
Install Python 3

Step 2:
Install required library:

pip install colorama

Step 3:
Open terminal inside project folder

Step 4:
Run the program:

python scanner.py

Step 5:
Enter folder path when prompted:

test_files


--------------------------------------------------
SAMPLE OUTPUT
--------------------------------------------------

[SAFE] No threats detected.

[THREAT DETECTED]
Malware Signature Matched!

[QUARANTINE]
virus.txt moved successfully.


--------------------------------------------------
EDUCATIONAL PURPOSE
--------------------------------------------------

This project is developed for educational and
learning purposes only.

The application simulates the basic functionality
of antivirus software using signature-based
detection techniques. It is not intended to
replace professional antivirus solutions.


--------------------------------------------------
FUTURE IMPROVEMENTS
--------------------------------------------------

- GUI Interface using Tkinter
- Real-Time File Monitoring
- Multi-threaded Scanning
- Cloud Signature Database
- Heuristic Malware Detection
- Scan History Dashboard


==================================================
                END OF README
==================================================