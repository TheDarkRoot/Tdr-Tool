#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
# Tertext v2.2.2 - Word finder (Python 3)
# Author: TheDarkRoot - https://github.com/TheDarkRoot

from __future__ import annotations

import argparse
import os
import random
import shutil
import sys

__version__ = "2.2.2"
VERSION = "v" + __version__
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
RAW_WORDLIST = "https://raw.githubusercontent.com/TheDarkRoot/Tdr-Tool/main/Tertext/wordlist.txt"


def _default_wordlist() -> str:
    """Prefer the wordlist.txt next to the script (git/Tdr-Tool); else the user data dir."""
    local = os.path.join(SCRIPT_DIR, "wordlist.txt")
    if os.path.exists(local):
        return local
    base = os.environ.get("XDG_DATA_HOME") or os.path.join(os.path.expanduser("~"), ".local", "share")
    return os.path.join(base, "tdr-tertext", "wordlist.txt")


DEFAULT_WORDLIST = _default_wordlist()


def update_wordlist() -> None:
    import urllib.request
    print(CC + " Downloading word list...\n" + W)
    try:
        with urllib.request.urlopen(RAW_WORDLIST, timeout=30) as r:
            data = r.read()
        os.makedirs(os.path.dirname(DEFAULT_WORDLIST) or ".", exist_ok=True)
        with open(DEFAULT_WORDLIST, "wb") as f:
            f.write(data)
        print(GG + " Done: " + DEFAULT_WORDLIST + "\n" + W)
    except Exception as e:
        print(RR + " Download error: " + str(e) + "\n" + W)
    sys.exit()

# Turkish Scrabble letter scores
SCORES = {}
for _pts, _letters in {
    1: "aeiklnrtuı", 2: "dmosyübğ", 3: "cçşzgh", 4: "pövı", 5: "f", 7: "j", 8: "",
}.items():
    for _ch in _letters:
        SCORES[_ch] = _pts


def word_score(word: str) -> int:
    return sum(SCORES.get(c, 0) for c in word)


# ---------------------------------------------------------------
# Colors: only in a real terminal (TTY) and not on Windows
# ---------------------------------------------------------------
# Color variables declared at module level for static analysis;
# their real values are assigned by _setup_colors() at runtime.
BB = YY = GG = WW = RR = CC = MM = B = Y = G = W = R = C = M = P = ""


def _setup_colors(enabled: bool) -> None:
    g = globals()
    codes = {
        "BB": "34;1", "YY": "33;1", "GG": "32;1", "WW": "0;1", "RR": "31;1",
        "CC": "36;1", "MM": "35;1", "B": "34;1", "Y": "33;1", "G": "32;1",
        "W": "0;1", "R": "31;1", "C": "36;1", "M": "35;1",
    }
    for n, c in codes.items():
        g[n] = ("\033[" + c + "m") if enabled else ""
    g["P"] = random.choice([g["BB"], g["YY"], g["GG"], g["RR"], g["CC"]]) if enabled else ""


_setup_colors(False)


# ---------------------------------------------------------------
# Turkish-aware lower/upper casing
#   I -> i, İ -> i  (Python's .lower() gets this wrong for Turkish)
# ---------------------------------------------------------------
def tr_lower(s: str) -> str:
    return s.replace("İ", "i").replace("I", "ı").lower()


def tr_capitalize(s: str) -> str:
    if not s:
        return s
    first = s[0].replace("i", "İ").replace("ı", "I").upper()
    return first + s[1:]


# ---------------------------------------------------------------
# Word logic
# ---------------------------------------------------------------
def is_word_possible(word: str, letters: str, wildcards: int = 0, repeat: bool = False) -> bool:
    if repeat:
        pool = set(letters)
        return all(c in pool for c in word)
    # the number of missing letters must not exceed the wildcard (?) count
    deficit = 0
    for char in set(word):
        need = word.count(char) - letters.count(char)
        if need > 0:
            deficit += need
    return deficit <= wildcards


def find_possible_words(letters: str, wordlist: list[str], min_len: int, wildcards: int = 0, repeat: bool = False) -> list[str]:
    return [w for w in wordlist
            if len(w) >= min_len and is_word_possible(w, letters, wildcards, repeat)]


def match_pattern(word: str, pattern: str) -> bool:
    """Crossword match: '_' in pattern is any letter, other chars are fixed."""
    if len(word) != len(pattern):
        return False
    return all(pc == "_" or pc == wc for wc, pc in zip(word, pattern))


def find_by_pattern(pattern: str, wordlist: list[str]) -> list[str]:
    pat = tr_lower(pattern)
    return [w for w in wordlist if match_pattern(w, pat)]


def load_wordlist(path: str) -> list[str]:
    try:
        with open(path, encoding="utf-8-sig", errors="ignore") as f:
            # keep only alphabetic words, normalized to Turkish lower case
            out = []
            for line in f:
                w = tr_lower(line.strip())
                if w and w.isalpha():
                    out.append(w)
            return out
    except FileNotFoundError:
        print(RR + " Error: wordlist not found (" + path + ")")
        print(GG + " Download with '" + os.path.basename(sys.argv[0]) + " -u' or use '-w <file>'.\n" + W)
        sys.exit(1)


# ---------------------------------------------------------------
# Output: columnar
# ---------------------------------------------------------------
def print_columns(words: list[str], show_score: bool = False) -> None:
    if not words:
        return
    if show_score:
        cells = [f"{i:03d}: {tr_capitalize(w)} ({word_score(w)})" for i, w in enumerate(words, start=1)]
    else:
        cells = [f"{i:03d}: {tr_capitalize(w)}" for i, w in enumerate(words, start=1)]
    cell_w = max(len(c) for c in cells) + 2
    term_w = shutil.get_terminal_size((80, 24)).columns
    cols = max(1, term_w // cell_w)
    rows = (len(cells) + cols - 1) // cols
    for r in range(rows):
        line = ""
        for c in range(cols):
            idx = c * rows + r
            if idx < len(cells):
                line += (GG + cells[idx]).ljust(cell_w + len(GG))
        print(line + W)


def banner() -> None:
    print(f"\n{P} #######{YY} ##################{P} #######{YY} ####################")
    print(f"{P}    #    ###### #####          #    ###### #    # #####")
    print(f"{P}    #    #      #    #         #    #       #  #    #")
    print(f"{P}    #    ###### #    #  ##     #    #####    ##     #")
    print(f"{P}    #    #      #####          #    #        ##     #")
    print(f"{P}    #    #      #   #          #    #       #  #    #")
    print(f"{P}    #    ###### #    #         #    ###### #    #   #")
    print(f"{YY}####################[{GG} TheDarkRoot{YY} ]####################\n")
    print(f"{GG}0{WW}{{======================{GG} INFO {WW}=======================}}0")
    print(f"{GG}|{YY} [{CC}={YY}]{WW} Name     {CC}:{WW} Tertext{GG}                              |")
    print(f"{GG}|{YY} [{CC}={YY}]{WW} Code     {CC}:{WW} Python3{GG}                              |")
    print(f"{GG}|{YY} [{CC}={YY}]{WW} Version  {CC}:{WW} {VERSION}{GG}                               |")
    print(f"{GG}|{YY} [{CC}={YY}]{WW} Author   {CC}:{WW} TheDarkRoot{GG}                          |")
    print(f"{GG}|{YY} [{CC}={YY}]{WW} Github   {CC}:{WW} https://github.com/TheDarkRoot{GG}       |")
    print(f"{GG}0{WW}{{===================================================}}0\n")


def run_once(letters: str, wordlist: list[str], min_len: int, by_score: bool = False, repeat: bool = False) -> None:
    letters = tr_lower(letters)
    wildcards = letters.count("?")
    pool = letters.replace("?", "")
    if not pool and wildcards == 0:
        print(YY + " Error: please enter some letters.\n" + W)
        return
    words = find_possible_words(pool, wordlist, min_len, wildcards, repeat)
    if not words:
        print(YY + " No matching words found.\n" + W)
        return
    if by_score:
        words = sorted(words, key=lambda w: (word_score(w), len(w)), reverse=True)
    else:
        words = sorted(words, key=len, reverse=True)
    print(CC + f" {len(words)} words found:\n" + W)
    print_columns(words, show_score=by_score)
    print()


def run_pattern(pattern: str, wordlist: list[str], by_score: bool = False) -> None:
    words = find_by_pattern(pattern, wordlist)
    if not words:
        print(YY + " No matching words found.\n" + W)
        return
    if by_score:
        words = sorted(words, key=lambda w: (word_score(w), len(w)), reverse=True)
    else:
        words = sorted(words)
    print(CC + f" {len(words)} words found:\n" + W)
    print_columns(words, show_score=by_score)
    print()


def main() -> None:
    parser = argparse.ArgumentParser(description="Tertext - find words you can make from a set of letters.")
    parser.add_argument("-l", "--letters", help="Letters (non-interactive).")
    parser.add_argument("-p", "--pattern", help="Crossword pattern: fixed letters + '_' blanks, e.g. k_t_p")
    parser.add_argument("-m", "--min", type=int, default=3, help="Minimum word length (default 3).")
    parser.add_argument("-w", "--wordlist", default=DEFAULT_WORDLIST, help="Path to the word list.")
    parser.add_argument("-s", "--score", action="store_true", help="Sort by Scrabble score and show the score.")
    parser.add_argument("-r", "--repeat", action="store_true", help="Allow each letter to be used more than once.")
    parser.add_argument("-u", "--update", action="store_true", help="Download the word list.")
    parser.add_argument("--no-color", action="store_true", help="Disable colored output.")
    parser.add_argument("--version", action="version", version="Tertext " + VERSION)
    args = parser.parse_args()
    if args.update:
        _setup_colors(enabled=sys.stdout.isatty() and sys.platform != "win32")
        update_wordlist()

    _setup_colors(enabled=(not args.no_color) and sys.stdout.isatty() and sys.platform != "win32")

    banner()
    print(CC + " Tip: '?' wildcard (kita?) | -p k_t_p crossword | -s score | -r repeat\n" + W)
    wordlist = load_wordlist(args.wordlist)

    if args.pattern is not None:
        run_pattern(args.pattern, wordlist, args.score)
        return

    if args.letters is not None:
        run_once(args.letters, wordlist, args.min, args.score, args.repeat)
        return

    while True:
        try:
            letters = input(CC + " Enter letters:~# " + GG)
        except (EOFError, KeyboardInterrupt):
            print(RR + "\n Exiting\n" + W)
            break
        print()
        if tr_lower(letters) == "q":
            print(RR + " Exiting\n" + W)
            break
        run_once(letters, wordlist, args.min, args.score, args.repeat)


if __name__ == "__main__":
    main()
