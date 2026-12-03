#!/usr/bin/env python3
"""The final scan every skill runs on what it wrote, and on its reply, before it hands anything back.

    python3 <plugin>/skills/_lib/scan.py --vault <vault root> [--client <slug>] [--reply <file> | --reply -] <files you wrote...>

Pipe the reply's draft on standard input with `--reply -`, so nothing is written to do it.

Each hit prints as one line:

    FIX     <path>:<line>  <kind>: <what was found>
    REVIEW  <path>:<line>  <kind>: <what was found>

FIX lines are rule breaks with one right answer: an em-dash, a word on the house blocklist or the vault's
avoid list, a price the offers file states with "from" written without it, a credential value, another
client named in the active client's files. REVIEW lines are claims that need a source the scanner cannot
see: what most or many buyers do, a comparison with anyone else. Cite the source in the vault, or cut the
line. From-price, majority, and comparison run on files and on the reply. Another client's name in the
reply is not flagged: that reason belongs in the reply. The exit code is 1 while any FIX line remains.

Why this exists: across eight measured batches, runs told to scan their own prose did not, and then told
the owner the scan came back clean. A check the run executes is a check that happens.
"""
import argparse, os, re, sys
from pathlib import Path

PLUGIN = Path(__file__).resolve().parents[2]
EM_DASH = "\u2014"

# ---------------------------------------------------------------- word lists
def house_blocklist(brand_md):
    """The words and phrases on BRAND.md's blocklist, the line under '## The blocklist' joined by ' · '."""
    try:
        text = Path(brand_md).read_text(encoding="utf-8")
    except OSError:
        return []
    m = re.search(r"(?ms)^## The blocklist\s*\n(.*?)(?=^## )", text)
    if not m:
        return []
    items = []
    for line in m.group(1).splitlines():
        if " · " in line:
            items += [w.strip().strip(".") for w in line.split(" · ") if w.strip()]
    return items

CATEGORY = {"jargon", "hype", "superlatives", "buzzwords", "adjectives", "emojis", "clichés", "cliches", "filler"}

def vault_avoid(vault, client):
    """The vault's own avoid list: Company/brand.md 'Words to avoid:' (Solo, Team), or the active client's
    context/brand.md 'Avoid:' (Agency). Quoted items are literal; unquoted single or hyphenated words are
    literal unless they name a category ("jargon"), which no scanner can match."""
    path = Path(vault) / ("Clients/%s/context/brand.md" % client if client else "Company/brand.md")
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return [], False
    out, bang = [], False
    for line in text.splitlines():
        m = re.match(r"\s*(?:[-*]\s*)?(?:words to avoid|avoid)\s*:\s*(.*)$", line, re.I)
        if not m:
            continue
        rest = m.group(1)
        quoted = re.findall(r'"([^"]+)"|“([^”]+)”', rest)
        for a, b in quoted:
            w = (a or b).strip()
            verb_only = bool(re.search(re.escape(w) + r'"?\s*\(as a verb\)', rest))
            out.append((w, verb_only))
        unquoted = re.sub(r'"[^"]*"(\s*\([^)]*\))?|“[^”]*”', "", rest)
        for part in re.split(r"[,;]", unquoted):
            p = part.strip().strip(".").strip()
            if not p:
                continue
            if "exclamation" in p.lower():
                bang = True
            elif re.fullmatch(r"[A-Za-z]+(?:-[A-Za-z]+)*", p) and p.lower() not in CATEGORY:
                out.append((p, False))
    return out, bang

def word_rx(w):
    body = r"\s+".join(re.escape(t) for t in w.split())
    return re.compile(r"(?<![\w-])" + body + r"(?:s|es|d|ed|ing)?(?![\w-])", re.I)

# ---------------------------------------------------------------- offers, clients
def from_prices(vault, client):
    """Amounts the offers file states with 'from' (or 'starts at'): '$1,900', '$52,000', '$1.5k'."""
    path = Path(vault) / ("Clients/%s/context/offers.md" % client if client else "Company/offers.md")
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return []
    found = re.findall(r"(?i)(?:from|starts? at|starting at)\s+(\$\d[\d,]*(?:\.\d+)?k?)", text)
    return sorted({a.rstrip(",.") for a in found})

def other_clients(vault, active):
    """Every other client's slug and display name, for the Agency firewall check."""
    root = Path(vault) / "Clients"
    names = []
    if not root.is_dir():
        return names
    for d in sorted(p for p in root.iterdir() if p.is_dir()):
        slugs = [d] if d.name != "_archive" else sorted(p for p in d.iterdir() if p.is_dir())
        for s in slugs:
            if s.name == active:
                continue
            forms = {s.name, s.name.replace("-", " ")}
            try:
                head = re.search(r"(?m)^#\s+Client\s+·\s+(.+)$", (s / "profile.md").read_text(encoding="utf-8"))
                if head:
                    forms.add(head.group(1).strip())
            except OSError:
                pass
            first = s.name.split("-")[0]
            if len(first) >= 4:
                forms.add(first)
            names.append((s.name, sorted(forms, key=len, reverse=True)))
    return names

# ---------------------------------------------------------------- claim patterns
AUDIENCE = (r"founders|buyers|teams|companies|clients|customers|owners|marketers|readers|businesses|startups|"
            r"agencies|operators|leaders|managers|brands|users|people|prospects|shoppers|patients|homeowners|"
            r"emails|posts|pages|sites|campaigns|products|leads|executives|execs|ceos|cmos|cfos|engineers|developers|reps|"
            r"sellers|decisions|deals|projects|manufacturers|plants|shops|practices|families")
MAJORITY = re.compile(r"(?i)\b(most|many|all|every|nearly all|almost all|the majority of|the vast majority of|a lot of|lots of|plenty of|countless|so many)\s+"
                      r"(?:[\w-]+\s+){0,3}?(?:" + AUDIENCE + r")\b|\bthe most common\b|\bmost (?:will|won't|never|don't|do not)\b")
COMPARATIVE = re.compile(r"(?i)\b(cheaper|faster|quicker|better|more affordable|less expensive|more effective|easier|"
                         r"stronger|smarter)\b[^.\n|]{0,40}\bthan\b")
SECRETS = [re.compile(p) for p in (
    r"\b(?:sk|rk|pk)_(?:live|test)_[A-Za-z0-9]{8,}", r"\b[a-z]{2,6}_live_[A-Za-z0-9]{8,}", r"\bxox[abprs]-[\w-]{10,}",
    r"\bgh[pousr]_[A-Za-z0-9]{20,}", r"\bAKIA[0-9A-Z]{16}\b", r"\bAIza[0-9A-Za-z_-]{35}\b",
    r"(?i)\b(?:api[ _-]?key|secret|token|password)\b\s*[:=]\s*[\"']?[A-Za-z0-9_\-./+]{16,}")]

def strip_code(text):
    """Code fences and inline code are notation: a claim pattern inside them is not prose."""
    out, fence = [], False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            fence = not fence
            out.append("")
            continue
        out.append("" if fence else re.sub(r"`[^`\n]*`", lambda m: " " * len(m.group(0)), line))
    return out

# ---------------------------------------------------------------- the scan
def scan_text(label, text, cfg, is_reply=False, in_active_client=False):
    hits = []
    raw = text.split("\n")
    prose = strip_code(text)
    for n, line in enumerate(raw, 1):
        if EM_DASH in line:
            i = line.index(EM_DASH)
            hits.append(("FIX", label, n, "em-dash", line[max(0, i - 30):i + 30].strip()))
        for w in cfg["house"]:
            m = word_rx(w).search(line)
            if m:
                hits.append(("FIX", label, n, "house blocklist", m.group(0)))
        for w, verb_only in cfg["avoid"]:
            m = word_rx(w).search(line)
            if m:
                hits.append(("REVIEW" if verb_only else "FIX", label, n,
                             "vault avoid list" + (" (avoid as a verb)" if verb_only else ""), m.group(0)))
        if cfg["bang"] and not is_reply and "!" in prose[n - 1] and re.search(r"\w!(?:\s|$)", prose[n - 1]):
            hits.append(("FIX", label, n, "vault avoid list", "exclamation mark"))
        for rx in SECRETS:
            if rx.search(line):
                hits.append(("FIX", label, n, "secret", "a credential value; cite where it lives, never the value"))
                break
        p = prose[n - 1]
        for amount in cfg["from"]:
            for m in re.finditer(re.escape(amount) + r"(?![\d,])", p):
                before = p[max(0, m.start() - 24):m.start()].lower()
                if not re.search(r"\b(from|starts? at|starting at|starts from)\s*$", before):
                    hits.append(("FIX", label, n, 'price without "from"', m.group(0) + " (the offers file says from " + amount + ")"))
        # A claim inside double quotes is being named (a buyer's question, the owner's words), not made.
        quoted = [q.span() for q in re.finditer(r'"[^"\n]*"|\u201c[^\u201d\n]*\u201d', p)]
        made = lambda m: not any(a <= m.start() < b for a, b in quoted)
        m = next((m for m in MAJORITY.finditer(p) if made(m)), None)
        if m:
            hits.append(("REVIEW", label, n, "majority claim", m.group(0) + ": cite the source in the vault, or cut"))
        m = next((m for m in COMPARATIVE.finditer(p) if made(m)), None)
        if m:
            hits.append(("REVIEW", label, n, "comparison", m.group(0) + ": cite both sides, or cut"))
        # The reply may name another client. The file checks above already ran for both.
        if is_reply:
            continue
        for slug, forms in cfg["others"]:
            for f in forms:
                m = re.search(r"(?<![\w-])" + re.escape(f) + r"(?![\w-])", line, re.I)
                if m:
                    hits.append(("FIX" if in_active_client else "REVIEW", label, n, "another client",
                                 m.group(0) + (" named in the active client's files; the reason goes in the reply"
                                               if in_active_client else " named in a shared file; firm files carry anonymized aggregates only")))
                    break
    return hits

def rel_parts(f, vault):
    """A path's parts relative to the vault root, or its own parts when it lies outside."""
    try:
        return Path(f).resolve().relative_to(Path(vault).resolve()).parts
    except ValueError:
        return Path(f).parts

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--vault", required=True, help="the vault root")
    ap.add_argument("--client", help="Agency: the active client's slug (inferred from the files when omitted)")
    ap.add_argument("--reply", help="the reply's draft, a file path or - for standard input")
    ap.add_argument("--brand", default=str(PLUGIN / "BRAND.md"), help="the house BRAND.md (default: the plugin's)")
    ap.add_argument("files", nargs="*")
    a = ap.parse_args(argv)
    vault = Path(a.vault)
    client = a.client
    if not client:
        slugs = set()
        for f in a.files:
            parts = rel_parts(f, vault)
            if len(parts) > 2 and parts[0] == "Clients" and parts[1] != "_archive":
                slugs.add(parts[1])
        client = next(iter(slugs)) if len(slugs) == 1 else None
    avoid, bang = vault_avoid(vault, client)
    cfg = {"house": house_blocklist(a.brand), "avoid": avoid, "bang": bang,
           "from": from_prices(vault, client), "others": other_clients(vault, client) if client else []}
    hits = []
    for f in a.files:
        p = Path(f)
        try:
            text = p.read_text(encoding="utf-8", errors="replace")
        except OSError as e:
            print(f"SKIP    {f}: {e}")
            continue
        rel = Path(*rel_parts(f, vault)) if rel_parts(f, vault) else p
        in_active = bool(client) and rel.parts[:2] == ("Clients", client)
        if rel.name in ("BRAND.md",) or (rel.parts[:1] == ("Company",) and rel.name == "brand.md") or rel.parts[-2:] == ("context", "brand.md"):
            cfg_file = dict(cfg, avoid=[], bang=False)  # the file that defines a list names its words
        else:
            cfg_file = cfg
        hits += scan_text(str(rel), text, cfg_file, in_active_client=in_active)
    if a.reply:
        text = sys.stdin.read() if a.reply == "-" else Path(a.reply).read_text(encoding="utf-8", errors="replace")
        hits += scan_text("reply", text, cfg, is_reply=True)
    for kind, label, n, what, found in hits:
        print(f"{kind:<7} {label}:{n}  {what}: {found}")
    fix = sum(1 for h in hits if h[0] == "FIX")
    review = len(hits) - fix
    scope = f"{len(a.files)} file(s)" + (" and the reply" if a.reply else "")
    print(f"scan: {fix} to fix, {review} to review, across {scope}" + (f" (Agency, client {client})" if client else ""))
    return 1 if fix else 0

if __name__ == "__main__":
    sys.exit(main())
