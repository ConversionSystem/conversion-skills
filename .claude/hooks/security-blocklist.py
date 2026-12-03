#!/usr/bin/python3 -I
"""Claude Code PreToolUse hook: blocks risky commands and secret-file reads.

Fails closed: any error while checking a call denies it. Settings also set
onFailure=block, so a crash or timeout blocks the call too.

Shared copy committed to each ConversionSystem repo; keep all copies identical.

Rules (added 2026-10-26 after the ConversionSystem security audit):
  push-main      git push to main/master, --all or --mirror, or a bare push while on main/master
  force-push     git push --force, --force-with-lease, -f, or a +refspec
  gh-delete      gh api -X DELETE, gh repo delete
  supabase-reset supabase db reset, supabase projects delete
  d1-destructive wrangler d1 delete; wrangler d1 execute --remote with DROP/DELETE/TRUNCATE/ALTER/UPDATE
  secret-read    reading or writing .env*, .dev.vars or .envrc (Bash, Read, Grep, Edit, Write, NotebookEdit, MultiEdit); vercel env pull
  pipe-to-shell  curl/wget output piped or substituted into a shell or interpreter

Blocked calls are logged (rule and first 200 characters) to ~/.claude/security-hook.log.
To run one of these yourself, use your own terminal; this hook only governs Claude.
"""
import json
import os
import re
import shlex
import subprocess
import sys
import time

LOG = os.path.expanduser("~/.claude/security-hook.log")
SAFE_ENV_SUFFIXES = (".example", ".sample", ".template", ".defaults", ".dist")
SECRET_FILE = re.compile(r"(?<![\w.$-])((?:\.env(?:\.[\w.-]+)?)|\.envrc|\.dev\.vars(?:\.[\w.-]+)?)(?![\w-])")
SEGMENT_SPLIT = re.compile(r"\|\||&&|;|\n|(?<![|>])\|(?!\|)")
SHELLS = r"(?:sudo\s+)?(?:env\s+\S+=\S+\s+)*(?:ba|z|da|k|fi)?sh|python3?|node|perl|ruby|php"


def deny(rule, reason, text):
    try:
        with open(LOG, "a") as fh:
            fh.write("%s\t%s\t%s\n" % (time.strftime("%Y-%m-%d %H:%M:%S"), rule, text[:200].replace("\n", " ")))
    except Exception:
        pass
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": "Blocked by security hook [%s]: %s If this is intended, the user can run it in their own terminal." % (rule, reason),
    }}))
    sys.exit(0)


def secret_paths(text):
    hits = []
    for m in SECRET_FILE.finditer(text):
        name = m.group(1)
        if not name.lower().endswith(SAFE_ENV_SUFFIXES):
            hits.append(name)
    return hits


def drop_option_values(toks, names):
    out, skip = [], False
    for t in toks:
        if skip:
            skip = False
            continue
        if t in names:
            skip = True
            continue
        if any(t.startswith(n + "=") for n in names if n.startswith("--")):
            continue
        out.append(t)
    return out


def harmless_env_segment(seg):
    """True when a segment names a secret file without reading or copying it."""
    s = seg.strip()
    if re.search(r"\$\(|`|<", s):  # command substitution or input redirection could read it
        return False
    try:
        toks = shlex.split(s)
    except ValueError:
        return False
    if not toks:
        return True
    cmd, args = os.path.basename(toks[0]), toks[1:]
    files = [t for t in args if not t.startswith("-")]
    if cmd in ("echo", "printf"):  # prints text only; a > or >> target is written, not read
        return True
    if cmd in ("ls", "touch", "rm") or (cmd in ("test", "[") and args[:1] and args[0] in ("-e", "-f", "-s")):
        return True
    if cmd in ("cat", "tee") and files and all(f.endswith(".gitignore") for f in files):
        return True
    if cmd in ("grep", "rg") and len(files) >= 2 and all(f.endswith(".gitignore") for f in files[1:]):
        return True
    if cmd == "git" and args:
        sub = args[0]
        if sub in ("check-ignore",) or args[:2] == ["rm", "--cached"] or args[:3] == ["rm", "-r", "--cached"] \
                or args[:2] == ["ls-files", "--error-unmatch"]:
            return True
        if sub == "commit":  # a commit message may mention .env; committing the file itself is not allowed
            return not secret_paths(" ".join(drop_option_values(args, ("-m", "--message"))))
    if cmd == "gh" and args[:1] and args[0] in ("pr", "issue"):
        rest = drop_option_values(args, ("-b", "--body", "-t", "--title"))
        return not secret_paths(" ".join(rest))
    return False


def current_branch(cwd):
    out = subprocess.run(["git", "-C", cwd, "rev-parse", "--abbrev-ref", "HEAD"],
                         capture_output=True, text=True, timeout=5)
    if out.returncode != 0:
        raise RuntimeError("cannot read branch")
    return out.stdout.strip()


def check_git_push(seg, cwd):
    m = re.search(r"\bgit\b((?:\s+-C\s+\S+|\s+-c\s+\S+)*)\s+push\b(.*)", seg, re.S)
    if not m:
        return
    c = re.search(r"-C\s+(\S+)", m.group(1))
    if c:
        cwd = os.path.join(cwd, os.path.expanduser(c.group(1).strip("'\"")))
    rest = m.group(2)
    try:
        args = shlex.split(rest, comments=False)
    except ValueError:
        args = rest.split()
    if any(a in ("--force", "-f", "--force-with-lease", "--force-if-includes") or a.startswith("--force-with-lease=")
           or (re.fullmatch(r"-[A-Za-z]+", a) and "f" in a) or a.startswith("+") for a in args):
        deny("force-push", "Force pushes rewrite shared history.", seg)
    if any(a in ("--all", "--mirror") for a in args):
        deny("push-main", "Pushing all branches includes main.", seg)
    positional = [a for a in args if not a.startswith("-")]
    for a in positional[1:]:
        target = a.split(":")[-1]
        if re.fullmatch(r"(refs/heads/)?(main|master)", target):
            deny("push-main", "Pushes to main/master must go through a pull request.", seg)
        if target in ("HEAD", "@") and current_branch(cwd) in ("main", "master", "HEAD"):
            deny("push-main", "HEAD is main/master here; push a feature branch and open a pull request.", seg)
    if len(positional) <= 1:
        branch = current_branch(cwd)
        if branch in ("main", "master", "HEAD"):
            deny("push-main", "This push targets %s; push a feature branch and open a pull request." % branch, seg)


def check_d1(seg, cwd):
    if re.search(r"\bwrangler\b.*\bd1\s+delete\b", seg):
        deny("d1-destructive", "Deleting a D1 database is irreversible.", seg)
    if not (re.search(r"\bwrangler\b.*\bd1\s+execute\b", seg) and "--remote" in seg):
        return
    destructive = re.compile(r"\b(DROP|DELETE|TRUNCATE|ALTER|UPDATE|REPLACE)\b", re.I)
    if destructive.search(seg):
        deny("d1-destructive", "Destructive SQL against a remote D1 database.", seg)
    f = re.search(r"--file[= ]\s*['\"]?([^'\"\s]+)", seg)
    if f:
        path = os.path.join(cwd, os.path.expanduser(f.group(1)))
        with open(path, errors="ignore") as fh:  # unreadable file raises, which denies
            if destructive.search(fh.read()):
                deny("d1-destructive", "The SQL file run against remote D1 contains destructive statements.", seg)


def check_bash(cmd, cwd):
    flat = cmd.replace("\\\n", " ")
    if re.search(r"\b(curl|wget)\b[^|;&]*\|\s*(%s)\b" % SHELLS, flat) \
            or re.search(r"\b(%s)\s+(-\w+\s+)*[\"']?(<\(|\$\(|`)\s*(curl|wget)\b" % SHELLS, flat) \
            or re.search(r"\b(source|\.)\s+<\(\s*(curl|wget)\b", flat):
        deny("pipe-to-shell", "Running a downloaded script without reviewing it.", cmd)
    if re.search(r"\bgh\s+api\b.*(-X|--method)[\s=]*['\"]?DELETE\b", flat, re.I | re.S) or re.search(r"\bgh\s+repo\s+delete\b", flat):
        deny("gh-delete", "Deleting GitHub resources through the API.", cmd)
    if re.search(r"\bsupabase\s+(db\s+reset|projects\s+delete)\b", flat):
        deny("supabase-reset", "This wipes a Supabase database or project.", cmd)
    if re.search(r"\bvercel\s+env\s+pull\b", flat):
        deny("secret-read", "This writes production secrets to a local file.", cmd)
    for seg in SEGMENT_SPLIT.split(flat):
        if not seg.strip():
            continue
        check_git_push(seg, cwd)
        check_d1(seg, cwd)
        if secret_paths(seg) and not harmless_env_segment(seg):
            deny("secret-read", "Commands may not read or copy secret files (%s)." % ", ".join(sorted(set(secret_paths(seg)))), cmd)
    # dotenv loaders read .env without naming the file.
    if re.search(r"load_dotenv\s*\(|dotenv['\"]?\s*\)?\s*\.config\s*\(|dotenv/config|dotenv_values\s*\(", flat):
        deny("secret-read", "Scripts may not load secret files through dotenv.", cmd)


def iter_paths(ti):
    """File paths a writing tool can name, including a batch of edits."""
    if not isinstance(ti, dict):
        return
    for key in ("file_path", "notebook_path", "path"):
        val = ti.get(key)
        if isinstance(val, str) and val:
            yield val
    edits = ti.get("edits")
    if isinstance(edits, list):
        for edit in edits:
            if not isinstance(edit, dict):
                continue
            for key in ("file_path", "notebook_path", "path"):
                val = edit.get(key)
                if isinstance(val, str) and val:
                    yield val


def check_secret_write(ti):
    for path in iter_paths(ti):
        hits = secret_paths(os.path.basename(path))
        if hits:
            deny("secret-read", "Writing secret files is blocked (%s)." % hits[0], path)


def main():
    data = json.loads(sys.stdin.read())
    tool = data.get("tool_name", "")
    ti = data.get("tool_input") or {}
    cwd = data.get("cwd") or os.getcwd()
    if tool == "Bash":
        check_bash(ti.get("command", ""), cwd)
    elif tool == "Read":
        hits = secret_paths(os.path.basename(ti.get("file_path", "")))
        if hits:
            deny("secret-read", "Reading secret files is blocked (%s)." % hits[0], ti.get("file_path", ""))
    elif tool == "Grep":
        target = " ".join(str(ti.get(k, "")) for k in ("path", "glob"))
        hits = secret_paths(target.replace("/", " "))
        if hits:
            deny("secret-read", "Searching inside secret files is blocked (%s)." % hits[0], target)
    elif tool in ("Edit", "Write", "NotebookEdit", "MultiEdit"):
        check_secret_write(ti)
    sys.exit(0)


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as exc:  # fail closed
        deny("hook-error", "The security check could not run (%s), so the call was blocked." % type(exc).__name__, "")
