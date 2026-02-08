import exifread

def parse_exif(path):
    data = {}
    try:
        with open(path, 'rb') as f:
            tags = exifread.process_file(f, details=False)
            for key in tags:
                data[key] = str(tags[key])
    except:
        pass
    return data
