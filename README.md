# MetaTrace

**MetaTrace** is a command-line metadata intelligence tool designed for **OSINT**, **OPSEC awareness**, and **digital forensics analysis**.  
It extracts, normalizes, and correlates metadata from common file formats to reveal hidden relationships and information leaks.

The tool is **defensive**, **educational**, and fully compatible with **Kali Linux** and **Termux (no root)**.

---

## Key Features

- Metadata extraction from:
  - Images: JPG, JPEG, PNG (EXIF)
  - Documents: PDF, DOCX
  - Audio: MP3, WAV, FLAC
- Recursive folder scanning
- Metadata correlation across multiple files
- Terminal and JSON output modes
- Privacy & OPSEC awareness use case
- Lightweight, fast, and offline
- GitHub-safe (no exploits, no malware)

---

## Use Cases

- OSINT investigations
- Digital forensics triage
- Privacy audits of shared files
- OPSEC self-assessment
- Educational analysis of metadata leaks

---

## How MetaTrace Works

1. **File Discovery**
   - Accepts a single file or a directory
   - Recursively scans all supported files

2. **Metadata Extraction**
   - Each file type is parsed with a dedicated parser:
     - EXIF (images)
     - PDF metadata
     - Office core properties
     - Audio tags

3. **Normalization**
   - Extracted metadata is converted into readable key–value pairs

4. **Correlation Engine**
   - Metadata values are compared across files
   - Repeated attributes (device, software, timestamps, authorship) are grouped
   - Correlations indicate potential relationships between files

5. **Reporting**
   - Human-readable CLI output
   - Optional structured JSON output for further analysis

---

## Installation

### Requirements
- Python 3.10 or newer
- pip

### Kali Linux
```bash
* git clone https://github.com/V0ID-D3A6/MetaTrace.git
* cd MetaTrace
* pip install .

---

### Termux Root/No Root
* pkg install python git -y
* git clone https://github.com/YOUR_USERNAME/MetaTrace.git
* cd MetaTrace
* pip install .

---

## Usage
###Scan a Single File
* metatrace example.jpg

###Scan an Entire Directory
* metatrace ./documents/

###JSON Output
* metatrace ./documents/ --json

---

## Output Example
[+] ./images/photo1.jpg
  Image Model: Xiaomi Redmi Note 11
  Software: MIUI Camera
  DateTimeOriginal: 2024:08:21 18:43:11

[+] ./reports/report.pdf
  /Producer: Microsoft Word
  /Author: John Doe

[!] CORRELATIONS FOUND:
  Software = MIUI Camera
    - ./images/photo1.jpg
    - ./images/photo2.jpg

---

## Supported File Types
| Type      | Extensions      |
| --------- | --------------- |
| Images    | .jpg .jpeg .png |
| Documents | .pdf .docx      |
| Audio     | .mp3 .wav .flac |

Unsupported files are silently skipped.

---

## Limitations
* No metadata modification or removal (analysis only)

* GPS data is reported only if present in EXIF

* No network access or cloud integration

---

## Legal Notice
MetaTrace is intended strictly for legal, educational, and defensive purposes.
You are responsible for complying with all applicable laws and regulations when analyzing files.

---

## License 
MIT License

---

## Author
V0ID-D3A6  
GitHub: https://github.com/V0ID-D3A6
Instagram: https://www.instagram.com/v0id_d3a6?igsh=MW4wNnh2ejB4ZXZxcw==

MetaTrace is developed as an independent OSINT and forensic awareness project,
focused on metadata intelligence, privacy analysis, and OPSEC education.

