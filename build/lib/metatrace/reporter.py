import json

def report_console(results, correlations):
    for file, meta in results.items():
        print(f"\n[+] {file}")
        for k, v in meta.items():
            print(f"  {k}: {v}")

    if correlations:
        print("\n[!] CORRELATIONS FOUND:")
        for k, v in correlations.items():
            print(f"  {k}")
            for f in v:
                print(f"    - {f}")

def report_json(results, correlations):
    return json.dumps({
        "results": results,
        "correlations": correlations
    }, indent=2)
