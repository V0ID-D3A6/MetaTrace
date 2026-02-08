from PyPDF2 import PdfReader

def parse_pdf(path):
    data = {}
    try:
        reader = PdfReader(path)
        info = reader.metadata
        if info:
            for k, v in info.items():
                data[k] = str(v)
    except:
        pass
    return data
