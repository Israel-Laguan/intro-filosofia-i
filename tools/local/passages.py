"""Is a quoted passage really in the text at its URL, and in the chapter it claims?

    python3 tools/local/passages.py fetch URL        save the page or PDF as plain text and print where
    python3 tools/local/passages.py check [FILE …]   check research/refs/RU-*.json (--fresh downloads again)

Each entry gives the words before and after the passage that a contents page can't fake:
{"id", "work", "edition", "url", "rights", "heading", "next_heading", "quote", "supports"}
When the URL opens another author's text, "access" is "quoted in" or "reported in", and
"original" is {"author", "work", "year", "page_reported"}: what that text quotes or describes.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
CACHE = ROOT / "build" / "texts"
FIELDS = ("id", "work", "edition", "url", "rights", "heading", "next_heading", "quote", "supports")
RIGHTS = ("public domain", "open licence", "copyright")
ACCESS = ("quoted in", "reported in")   # no "access": the work itself was opened
MAX_COPYRIGHT = 14   # words quoted from a protected text
MIN_SECTION = 40     # words; a contents page has almost none between two headings


class _Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.out, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        self.skip += tag in ("script", "style")
        if tag in ("p", "br", "div", "tr", "li", "h1", "h2", "h3", "h4", "h5", "h6"):
            self.out.append("\n")

    def handle_endtag(self, tag):
        self.skip -= tag in ("script", "style") and self.skip > 0

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)


def to_text(raw):
    if raw.startswith(b"%PDF"):
        done = subprocess.run(["pdftotext", "-", "-"], input=raw, capture_output=True, check=True, timeout=120)
        return done.stdout.decode("utf-8", "replace")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        text = raw.decode("cp1252", "replace")
    if re.search(r"<(html|body|div|p)\b", text[:5000], re.I):
        parser = _Text()
        parser.feed(text)
        text = "".join(parser.out).replace("\f", "\n")
    return text


def is_robot_check(text):
    return len(text.split()) < 200 and bool(re.search(r"captcha|checking your browser|just a moment|are you a robot", text, re.I))


def fetch(url, fresh=False):
    if not re.match(r"https?://", url):
        raise ValueError(f"not a web address: {url}")
    url = url.partition("#")[0]
    path = CACHE / (hashlib.sha256(url.encode()).hexdigest()[:16] + ".txt")
    if fresh or not path.exists():
        done = subprocess.run(["curl", "-sSL", "--fail", "--compressed", "--max-time", "60", "--retry", "2",
                               "--max-filesize", "80000000", "-A", "Mozilla/5.0", "--", url], capture_output=True)
        if done.returncode:
            raise OSError(done.stderr.decode("utf-8", "replace").strip() or f"curl error {done.returncode}")
        text = to_text(done.stdout)
        if is_robot_check(text):
            raise OSError("the site asked for a robot check instead of sending the text: use another open copy")
        CACHE.mkdir(parents=True, exist_ok=True)
        part = path.with_suffix(f".{os.getpid()}")
        part.write_text(text, encoding="utf-8")
        part.replace(path)
    return path


def norm(text):
    """Words only, so line breaks, case, hyphenation and typography don't matter."""
    text = re.sub(r"(?<=\w)[-\u00ad]\s*\n\s*(?=\w)", "", text)
    return " " + " ".join(re.findall(r"\w+", re.sub(r"['’‘]", "", text).casefold())) + " "


def verdict(entry, text):
    """(problem or None, where) for one entry against the plain text of its URL."""
    missing = [f for f in FIELDS if f not in entry]
    if missing:
        return f"no field {', '.join(missing)}", ""
    if entry["rights"] not in RIGHTS:
        return f"rights must be one of: {', '.join(RIGHTS)}", ""
    if "access" in entry or "original" in entry:
        if entry.get("access") not in ACCESS:
            return f"access must be one of: {', '.join(ACCESS)}", ""
        gaps = [f for f in ("author", "work", "year") if not (entry.get("original") or {}).get(f)]
        if gaps:
            return f"no {', '.join(gaps)} in original", ""
    quote, head = norm(entry["quote"]), norm(entry["heading"] or "")
    after = norm(entry["next_heading"] or "")
    count = len(quote.split())
    if count < 5:
        return "quote shorter than 5 words", ""
    if entry["rights"] == "copyright" and count > MAX_COPYRIGHT:
        return f"{count} words quoted from a protected text (at most {MAX_COPYRIGHT})", ""
    if not head.strip():
        return "no heading", ""
    pages = [norm(p) for p in text.split("\f")]
    body = "".join(p[:-1] for p in pages) + " "
    spots = [m.start() for m in re.finditer(re.escape(quote.rstrip()) + "(?= )", body)]
    if not spots:
        return "quote not in the text", ""
    problem = ""
    for at in spots:                      # a passage may also be in a preface or a contents list
        start = body.rfind(head, 0, at + 1)
        if start < 0:
            problem = f"heading “{entry['heading']}” is not before the quote"
            continue
        end = body.find(after, start + len(head) - 1) if after.strip() else len(body)
        if end < 0:
            problem = f"next heading “{entry['next_heading']}” not found after the heading"
        elif end < at:
            problem = f"the quote comes after “{entry['next_heading']}”: wrong chapter"
        elif len(body[start:end].split()) < MIN_SECTION:
            problem = "almost no text between the headings: a contents page?"
        else:
            where = f"{at / len(body):.0%} into the text"
            if len(pages) > 1:
                seen = 0
                for number, page in enumerate(pages, 1):
                    seen += len(page) - 1
                    if at < seen:
                        where = f"page {number} of the PDF file"
                        break
            return None, where + ("" if after.strip() else ", end of section not checked")
    return problem, ""


def fetch_all(urls, fresh):
    """{url: path or error}. Each page once; sites side by side, one request at a time to each."""
    sites = {}
    for url in dict.fromkeys(urls):
        sites.setdefault(urlsplit(url).netloc, []).append(url)

    def one_site(pages):
        got = {}
        for url in pages:
            try:
                got[url] = fetch(url, fresh)
            except (OSError, ValueError, subprocess.SubprocessError) as error:
                got[url] = error
        return got

    found = {}
    with ThreadPoolExecutor(8) as pool:
        for got in pool.map(one_site, sites.values()):
            found |= got
    return found


def check(files, fresh=False):
    entries = [e for file in files for e in json.loads(Path(file).read_text(encoding="utf-8"))]
    pages = fetch_all([e.get("url", "") for e in entries], fresh)
    bad, total = 0, len(entries)
    for entry in entries:
        page = pages[entry.get("url", "")]
        if isinstance(page, Exception):
            problem, where = f"can't open the URL: {page}", ""
        else:
            problem, where = verdict(entry, page.read_text(encoding="utf-8"))
        bad += bool(problem)
        print(f"{'FAIL' if problem else 'ok  '} {entry.get('id', '?')}  {entry.get('work', '?')[:50]}: {problem or where}")
    print(f"{total - bad} of {total} passages found where they say")
    return bad


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--fresh"]
    if args[:1] == ["fetch"] and len(args) == 2:
        saved = fetch(args[1], "--fresh" in sys.argv)
        print(saved, f"{len(saved.read_text(encoding='utf-8').split())} words")
    elif args[:1] == ["check"]:
        sys.exit(bool(check(args[1:] or sorted((ROOT / "research/refs").glob("RU-*.json")), "--fresh" in sys.argv)))
    else:
        sys.exit(__doc__)
