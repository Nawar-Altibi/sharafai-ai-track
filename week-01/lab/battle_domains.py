"""Prompt Battle - count unique domains in a huge URL file.

- Streams the file line by line (O(1) memory per line, O(N) time, one pass).
- Normalises: lowercase, ignores scheme (http/https), strips port, user info,
  trailing dot, and common prefixes (www., m.).
- Skips blank lines, comments and malformed URLs (counted and reported).
Usage: python battle_domains.py urls.txt [top_n]
"""
import sys
from collections import Counter
from urllib.parse import urlsplit

PREFIXES = ("www.", "m.")


def extract_domain(line: str):
    url = line.strip()
    if not url or url.startswith("#"):
        return None
    if "://" not in url:          # e.g. "example.com/path"
        url = "http://" + url
    try:
        host = urlsplit(url).hostname  # lowercases, drops port and user info
    except ValueError:
        return None
    if not host or "." not in host:
        return None
    host = host.rstrip(".")
    for prefix in PREFIXES:
        if host.startswith(prefix):
            host = host[len(prefix):]
            break
    return host


def count_domains(path: str):
    counts, bad = Counter(), 0
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            domain = extract_domain(line)
            if domain:
                counts[domain] += 1
            elif line.strip() and not line.lstrip().startswith("#"):
                bad += 1
    return counts, bad


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "battle_urls_sample.txt"
    top_n = int(sys.argv[2]) if len(sys.argv) > 2 else None
    counts, bad = count_domains(path)
    for domain, n in counts.most_common(top_n):
        print(f"{n}\t{domain}")
    print(f"# unique domains: {len(counts)}, malformed lines skipped: {bad}", file=sys.stderr)
