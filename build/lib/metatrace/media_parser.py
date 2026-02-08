from mutagen import File

def parse_media(path):
    data = {}
    try:
        audio = File(path)
        if audio and audio.tags:
            for k, v in audio.tags.items():
                data[k] = str(v)
    except:
        pass
    return data
