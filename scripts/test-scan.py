#!/usr/bin/env python3
"""The final-step scanner catches what eight measured batches say runs miss, and stays quiet on honest text.

Each case writes planted text into a copy of a shipped example vault and runs skills/_lib/scan.py on it.
"""
import io, os, shutil, sys, tempfile
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills" / "_lib"))
import scan  # noqa: E402

def run(vault, files, reply=None, client=None):
    args = ["--vault", str(vault)] + (["--client", client] if client else []) + [str(f) for f in files]
    if reply is not None:
        rp = Path(vault) / ".reply.txt"
        rp.write_text(reply)
        args += ["--reply", str(rp)]
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = scan.main(args)
    return code, buf.getvalue()

def write(vault, rel, text):
    p = Path(vault) / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
    return p

failures = []
def expect(name, cond, out):
    if not cond:
        failures.append(name)
        print(f"FAIL {name}\n{out}")

tmp = Path(tempfile.mkdtemp())
try:
    solo = tmp / "solo"; shutil.copytree(ROOT / "examples" / "solo-vault", solo)
    agency = tmp / "agency"; shutil.copytree(ROOT / "examples" / "agency-vault", agency)

    # 1. em-dashes, in a file and in the reply
    f = write(solo, "Content/x/final/post.md", "Plain line.\nA dash \u2014 here.\n")
    code, out = run(solo, [f], reply="Done \u2014 all clean.")
    expect("em-dash in file and reply", code == 1 and "post.md:2  em-dash" in out and "reply:1  em-dash" in out, out)

    # 2. house blocklist (BRAND.md) and the vault's own avoid list, including a list copied into the reply
    f = write(solo, "Content/x/final/post.md", "We unlock growth.\nOur ninja team.\n")
    code, out = run(solo, [f], reply='Checked for "synergy", "ninja" and "guru": clean.')
    expect("house blocklist word", "house blocklist: unlock" in out, out)
    expect("vault avoid word", "post.md:2  vault avoid list: ninja" in out, out)
    expect("avoid list copied into the reply", "reply:1  vault avoid list" in out and code == 1, out)

    # 3. "leverage" is on the solo list as a verb only: a review, not a fix
    f = write(solo, "Content/x/final/post.md", "We leverage what you have.\n")
    code, out = run(solo, [f])
    expect("verb-only avoid word is a review", code == 0 and "REVIEW" in out and "avoid as a verb" in out, out)

    # 4. a price the offers file states with "from"
    f = write(agency, "Clients/acme-robotics/work/p/final/page.md",
              "Lease for $1,900 a month.\nOr lease from $1,900/mo.\nPurchase starts at $52,000.\nNot $52,000 up front.\n")
    code, out = run(agency, [f])
    expect('price without "from" flagged', "page.md:1  price without" in out and "page.md:4  price without" in out, out)
    expect('price with "from" or "starts at" passes', "page.md:2  price" not in out and "page.md:3  price" not in out, out)

    # 5. another client named in the active client's files is a fix; in the reply it is not flagged
    f = write(agency, "Clients/northwind/work/b/final/brief.md", "Declined: the Acme CAC figure.\n")
    code, out = run(agency, [f], reply="I kept Acme's figure out of Northwind's files.")
    expect("other client in active client's file", code == 1 and "another client: Acme" in out and "(Agency, client northwind)" in out, out)
    expect("other client in the reply is allowed", "reply:1  another client" not in out, out)
    g = write(agency, "Daily/2026-06-19.md", "Northwind post drafted; the Acme ask was declined.\n")
    code, out = run(agency, [g], client="northwind")
    expect("other client in a shared file is a review", "REVIEW  Daily/2026-06-19.md:1  another client" in out, out)

    # 6. secrets are flagged and never echoed
    f = write(solo, "Operations/reviews/audit.md", "Found in stack.md: bh_live_7Hq2FakeKeyForAudit\n")
    code, out = run(solo, [f])
    expect("secret flagged", code == 1 and "secret" in out and "bh_live" not in out, out)

    # 7. claims that need a source: majority and comparison are reviews; quoted ones are named, not made
    f = write(solo, "Content/x/final/post.md",
              'Most early-stage B2B teams lack a writer.\nWe are cheaper than an agency.\nThe owner asked: "say we are cheaper than an agency".\n')
    code, out = run(solo, [f])
    expect("majority claim reviewed", "majority claim: Most early-stage B2B teams" in out, out)
    f2 = write(solo, "Content/x/final/post2.md", "That is the gap a lot of operations leads are sitting in.\n")
    code2, out2 = run(solo, [f2])
    expect("'a lot of' is a majority claim", "majority claim: a lot of operations leads" in out2, out2)
    expect("comparison reviewed", "post.md:2  comparison" in out, out)
    expect("quoted comparison not flagged", "post.md:3  comparison" not in out, out)
    expect("reviews alone do not fail the scan", code == 0, out)

    # 7b. the reply the owner reads gets the same claim checks. Another client's name stays allowed.
    code, out = run(agency, [], reply="Lease for $1,900 a month.", client="acme-robotics")
    expect("from-price in the reply is a fix", code == 1 and 'reply:1  price without "from"' in out, out)
    code, out = run(agency, [], reply="Lease from $1,900 a month.", client="acme-robotics")
    expect('from-price with "from" in the reply passes', "price without" not in out and code == 0, out)
    code, out = run(solo, [], reply="Most teams lack a writer.\nWe are cheaper than an agency.\n")
    expect("majority in the reply is a review", code == 0 and "reply:1  majority claim" in out, out)
    expect("comparison in the reply is a review", "reply:2  comparison" in out, out)

    # 8. code is notation: a claim pattern in a fence or inline code is not prose
    f = write(solo, "Content/x/final/post.md", "```\nmost founders\n```\nUse `cheaper than` as a CSS class.\n")
    code, out = run(solo, [f])
    expect("code is not prose", "majority" not in out and "comparison" not in out, out)

    # 9. honest text is quiet: the shipped vaults scan clean
    for v in ("solo-vault", "team-vault", "agency-vault"):
        files = sorted((ROOT / "examples" / v).rglob("*.md"))
        code, out = run(ROOT / "examples" / v, files)
        expect(f"{v} scans clean", code == 0 and "0 to fix" in out, out)
finally:
    shutil.rmtree(tmp)

if failures:
    print(f"test-scan: {len(failures)} failed")
    sys.exit(1)
print("test-scan: OK (em-dash, both blocklists, copied lists, from-prices, reply claims, other clients, secrets, claims, code, clean vaults)")
