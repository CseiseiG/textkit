#!/usr/bin/env python3
"""TextKit - a tiny dependency-free text toolkit.

Commands:
  stats   Word / character / sentence count and estimated reading time
  slug    Turn a title into a URL slug
  case    Convert text to upper / lower / title / snake / kebab case
"""
import argparse, math, re, sys, unicodedata

def slugify(text):
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text.strip().lower())
    return re.sub(r"-+", "-", text).strip("-")

def convert_case(text, style):
    words = re.findall(r"[A-Za-z0-9]+", text)
    if style == "upper":
        return text.upper()
    if style == "lower":
        return text.lower()
    if style == "title":
        return text.title()
    if style == "snake":
        return "_".join(w.lower() for w in words)
    if style == "kebab":
        return "-".join(w.lower() for w in words)
    raise ValueError(style)

def stats(text):
    words = re.findall(r"\S+", text)
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    minutes = len(words) / 200.0  # average reading speed
    return {
        "words": len(words),
        "characters": len(text),
        "characters_no_spaces": len(text.replace(" ", "")),
        "sentences": len(sentences),
        "reading_time_min": max(1, math.ceil(minutes)) if words else 0,
    }

def read_input(args):
    if args.file:
        with open(args.file, encoding="utf-8") as f:
            return f.read()
    return args.text or ""

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="TextKit - tiny text toolkit")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("stats", help="Count words and estimate reading time")
    s.add_argument("text", nargs="?", default="")
    s.add_argument("--file", help="Read text from a file instead")

    sl = sub.add_parser("slug", help="Turn a title into a URL slug")
    sl.add_argument("text")

    c = sub.add_parser("case", help="Convert text case")
    c.add_argument("style", choices=["upper", "lower", "title", "snake", "kebab"])
    c.add_argument("text")

    a = p.parse_args()
    if a.cmd == "stats":
        text = read_input(a)
        if not text:
            print("No text given. Pass text or --file.", file=sys.stderr); sys.exit(1)
        for k, v in stats(text).items():
            print(f"{k}: {v}")
    elif a.cmd == "slug":
        print(slugify(a.text))
    elif a.cmd == "case":
        print(convert_case(a.text, a.style))
