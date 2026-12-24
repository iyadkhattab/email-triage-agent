"""jobs.py: read the public job lists of the companies in companies.txt and keep only what is new.
Writes new_jobs.md (one line per job) and the full posts in posts/. Reads only: it never applies, logs in or sends anything.
A job counts as new until today.md has been written after it was found, so a run that stops halfway loses nothing."""
import html, json, os, re, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
URLS = {"greenhouse": "https://boards-api.greenhouse.io/v1/boards/{}/jobs?content=true",
        "lever": "https://api.lever.co/v0/postings/{}?mode=json",
        "ashby": "https://api.ashbyhq.com/posting-api/job-board/{}"}

def text(s):
    """HTML to plain text."""
    s = re.sub(r"<(br|/p|/li|/h\d|/div)\b[^>]*>", "\n", s or "")
    s = html.unescape(re.sub(r"<[^>]+>", "", s))
    return re.sub(r"\n\s*\n+", "\n", re.sub(r"[ \t\xa0]+", " ", s)).strip()

def one_line(s): return re.sub(r"\s+", " ", str(s or "")).replace("|", ",").strip()

def tidy(system, j):
    if system == "greenhouse":  # its text arrives escaped once more than the others
        return j["id"], j["title"], (j.get("location") or {}).get("name"), j["absolute_url"], text(html.unescape(j.get("content") or ""))
    if system == "ashby":
        places = [j.get("location")] + [x.get("location") for x in j.get("secondaryLocations") or []] + (["Remote"] if j.get("isRemote") else [])
        return j["id"], j["title"], "; ".join(dict.fromkeys(p for p in places if p)), j["jobUrl"], j.get("descriptionPlain") or text(j.get("descriptionHtml"))
    c = j.get("categories") or {}
    places = c.get("allLocations") or [c.get("location")]
    lists = [f"{x.get('text', '')}\n{text(x.get('content'))}" for x in j.get("lists") or []]
    return j["id"], j["text"], "; ".join(p for p in [*places, j.get("workplaceType")] if p), j["hostedUrl"], "\n".join([j.get("descriptionPlain") or "", *lists, j.get("additionalPlain") or ""])

def read(line):
    """One line of companies.txt -> (name, jobs, problem)."""
    try:
        system, company = line.split()
        ask = urllib.request.Request(URLS[system].format(company), headers={"User-Agent": "morning-job-list/1.0 (personal job search)"})
        with urllib.request.urlopen(ask, timeout=30) as r: data = json.load(r)
    except Exception as e: return line, [], f"{type(e).__name__}: {e}"
    jobs, skipped = [], 0
    for j in data if system == "lever" else data["jobs"]:
        if j.get("isListed") is False: continue  # Ashby: only for people with a direct link
        try: i, title, place, url, post = tidy(system, j)
        except Exception: skipped += 1; continue
        jobs.append(dict(key=f"{system}/{company}/{i}", company=company, title=one_line(title), place=one_line(place), url=url, post=post))
    return line, jobs, f"{skipped} jobs had no title or link" if skipped else None

def load(name):
    p = HERE / name
    return json.loads(p.read_text("utf-8")) if p.exists() else {}

def save(name, content):
    """Write beside the file, then swap, so a crash never leaves half a file."""
    tmp = HERE / (name + ".tmp"); tmp.write_text(content, "utf-8"); os.replace(tmp, HERE / name)

def main():
    lines = [l.split("#")[0].strip() for l in (HERE / "companies.txt").read_text("utf-8-sig").splitlines()]
    words = [w.strip().lower() for l in lines if l.startswith("titles:") for w in l[7:].split(",") if w.strip()]
    companies = list(dict.fromkeys(l for l in lines if l and not l.startswith("titles:")))
    results = list(ThreadPoolExecutor(6).map(read, companies))

    seen, today, waiting = load("seen.json"), HERE / "today.md", HERE / "waiting.json"
    done = waiting.exists() and today.exists() and today.stat().st_mtime > waiting.stat().st_mtime
    new = {} if done else load("waiting.json")
    total, problems = 0, []
    for name, jobs, problem in results:
        print(f"{name:26} {len(jobs):5} open" + (f"   PROBLEM: {problem}" if problem else ""))
        if problem: problems.append(f"{name} ({problem})")
        total += len(jobs)
        if not jobs: continue
        first = name not in seen  # everything is new at a new company, so only take titles you asked for
        old = set(seen.get(name, []))
        for j in jobs:
            if j["key"] not in old and (not first or not words or any(w in j["title"].lower() for w in words)): new[j["key"]] = j
        seen[name] = sorted(old | {j["key"] for j in jobs})

    save("waiting.json", json.dumps(new, ensure_ascii=False))
    posts = HERE / "posts"; posts.mkdir(exist_ok=True)
    for old_post in posts.glob("*.txt"): old_post.unlink()
    rows = []
    for j in sorted(new.values(), key=lambda j: j["title"]):
        name = re.sub(r"[^A-Za-z0-9-]+", "-", j["key"]) + ".txt"
        (posts / name).write_text(f"{j['title']}\n{j['company']}\n{j['place']}\n{j['url']}\n\n{j['post']}", "utf-8")
        rows.append(f"- {j['title']} | {j['company']} | {j['place']} | posts/{name}")
    rows.append(f"\n{total} open jobs, {len(new)} new. Problems: {'; '.join(problems) or 'none'}.")
    save("new_jobs.md", "\n".join(rows) + "\n")
    save("seen.json", json.dumps(seen))
    print(rows[-1].strip())

if __name__ == "__main__": main()
