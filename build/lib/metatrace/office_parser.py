from docx import Document

def parse_docx(path):
    data = {}
    try:
        doc = Document(path)
        core = doc.core_properties
        for attr in dir(core):
            if not attr.startswith("_"):
                value = getattr(core, attr)
                if value:
                    data[attr] = str(value)
    except:
        pass
    return data
