import argparse
from .scanner import scan_path
from .exif_parser import parse_exif
from .pdf_parser import parse_pdf
from .office_parser import parse_docx
from .media_parser import parse_media
from .correlator import correlate
from .reporter import report_console, report_json

def main():
    parser = argparse.ArgumentParser(description="MetaTrace - Metadata Intelligence Tool")
    parser.add_argument("path", help="File or folder")
    parser.add_argument("--json", action="store_true", help="JSON output")
    args = parser.parse_args()

    files = scan_path(args.path)
    results = {}

    for f in files:
        meta = {}
        lf = f.lower()
        if lf.endswith((".jpg", ".jpeg", ".png")):
            meta = parse_exif(f)
        elif lf.endswith(".pdf"):
            meta = parse_pdf(f)
        elif lf.endswith(".docx"):
            meta = parse_docx(f)
        elif lf.endswith((".mp3", ".wav", ".flac")):
            meta = parse_media(f)

        if meta:
            results[f] = meta

    correlations = correlate(results)

    if args.json:
        print(report_json(results, correlations))
    else:
        report_console(results, correlations)
