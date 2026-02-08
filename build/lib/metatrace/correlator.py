from collections import defaultdict

def correlate(results):
    correlations = defaultdict(list)

    for file, meta in results.items():
        for key, value in meta.items():
            if len(value) > 3:
                correlations[(key, value)].append(file)

    return {
        f"{k[0]} = {k[1]}": v
        for k, v in correlations.items() if len(v) > 1
    }
