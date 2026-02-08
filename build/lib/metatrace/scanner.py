import os

def scan_path(path):
    files = []
    if os.path.isfile(path):
        files.append(path)
    else:
        for root, _, filenames in os.walk(path):
            for f in filenames:
                files.append(os.path.join(root, f))
    return files
