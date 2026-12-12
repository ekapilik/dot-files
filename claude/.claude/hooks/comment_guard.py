#!/usr/bin/env python3
import json
import os
import subprocess
import sys

THRESHOLD = 3
PREFIXES = {
    "#": {".py", ".sh", ".bash", ".zsh", ".yaml", ".yml", ".toml", ".cmake", ".bzl", ".bazel", ".pyi"},
    "//": {".c", ".cc", ".cpp", ".cxx", ".h", ".hh", ".hpp", ".js", ".mjs", ".ts", ".tsx", ".jsx", ".rs", ".go", ".java", ".proto", ".css"},
}
BLOCK = ("/*", "* ", "*/", "<!--")
EXEMPT_PARTS = ("/.claude/", "/memory/", "/notes/")


def comment_prefixes(path):
    base = os.path.basename(path)
    ext = os.path.splitext(path)[1].lower()
    if base in ("CMakeLists.txt", "BUILD", "WORKSPACE", "Dockerfile", "Makefile"):
        return ("#",)
    if ext in (".xml", ".xacro", ".launch", ".urdf", ".html", ".sdf"):
        return ("<!--",)
    out = tuple(p for p, exts in PREFIXES.items() if ext in exts)
    if out and "//" in out:
        out += BLOCK
    return out


def count(text, prefixes):
    n = 0
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("#!"):
            continue
        if any(s.startswith(p) for p in prefixes):
            n += 1
    return n


def head_version(path):
    try:
        d = os.path.dirname(path) or "."
        rel = subprocess.run(["git", "-C", d, "ls-files", "--full-name", path], capture_output=True, text=True, timeout=5).stdout.strip()
        if not rel:
            return ""
        return subprocess.run(["git", "-C", d, "show", f"HEAD:{rel}"], capture_output=True, text=True, timeout=5).stdout
    except Exception:
        return ""


def main():
    data = json.load(sys.stdin)
    ti = data.get("tool_input", {})
    path = ti.get("file_path", "")
    if not path or any(p in path for p in EXEMPT_PARTS):
        return 0
    prefixes = comment_prefixes(path)
    if not prefixes:
        return 0
    tool = data.get("tool_name")
    if tool == "Write":
        added = count(ti.get("content", ""), prefixes) - count(head_version(path), prefixes)
    elif tool == "Edit":
        added = count(ti.get("new_string", ""), prefixes) - count(ti.get("old_string", ""), prefixes)
    elif tool == "MultiEdit":
        added = sum(count(e.get("new_string", ""), prefixes) - count(e.get("old_string", ""), prefixes) for e in ti.get("edits", []))
    else:
        return 0
    if added > THRESHOLD:
        print(
            f"comment_guard: this edit adds {added} comment lines to {path}. The user wants minimal in-code comments: "
            "remove every comment that restates the code, narrates history/scenarios, or explains the obvious. "
            "Keep only non-obvious WHY (hidden constraint, workaround). Edit the file now to trim them.",
            file=sys.stderr,
        )
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
