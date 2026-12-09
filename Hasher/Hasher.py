#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
# Hasher v2.2.1 - Hash Cracker (Python 3)
# Author: TheDarkRoot - https://github.com/TheDarkRoot

import argparse
import binascii
import hashlib
import multiprocessing as mp
import os
import random
import sys
import time
import urllib.parse
import urllib.request

__version__ = "2.2.2"
VERSION = "v" + __version__
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
RAW_WORDLIST = "https://raw.githubusercontent.com/TheDarkRoot/Tdr-Tool/main/Hasher/Wordlist.txt"


def _default_wordlist():
    """Önce betik yanındaki (git/Tdr-Tool) Wordlist.txt; yoksa kullanıcı veri dizini
    (pip ile kurulduğunda site-packages yazılabilir olmayabilir)."""
    local = os.path.join(SCRIPT_DIR, "Wordlist.txt")
    if os.path.exists(local):
        return local
    base = os.environ.get("XDG_DATA_HOME") or os.path.join(os.path.expanduser("~"), ".local", "share")
    return os.path.join(base, "tdr-hasher", "Wordlist.txt")


DEFAULT_WORDLIST = _default_wordlist()


# ---------------------------------------------------------------
# Renkler: yalnız gerçek terminalde (TTY) ve Windows dışında
# ---------------------------------------------------------------
# Renk degiskenleri: statik analiz icin modul duzeyinde tanimli;
# gercek degerleri _setup_colors() calisma zamaninda atar.
BB = YY = GG = WW = RR = CC = MM = B = Y = G = W = R = C = M = P = ""


def _setup_colors(enabled):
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


def _md4(data):
    try:
        h = hashlib.new("md4")
        h.update(data)
        return h.digest()
    except Exception:
        from passlib.crypto.digest import lookup_hash
        return lookup_hash("md4").const(data).digest()


try:
    from passlib.hash import lmhash as lmhash
    from passlib.hash import mssql2000 as ms20
    from passlib.hash import mssql2005 as ms25
    from passlib.hash import mysql41 as m25
    from passlib.hash import mysql323 as m20
    from passlib.hash import nthash as nthash
    HAVE_PASSLIB = True
except ImportError:
    HAVE_PASSLIB = False

try:
    import progressbar
    HAVE_PROGRESSBAR = True
except ImportError:
    HAVE_PROGRESSBAR = False

PASSLIB_TYPES = ("mysql1323", "mysql41", "mssql2000", "mssql2005", "nthash", "lmhash")

LEN = {
    "mysql1323": 16, "mysql41": 41, "mssql2000": 94, "mssql2005": 52,
    "md": 32, "sha1": 40, "sha224": 56, "sha256": 64, "sha384": 96, "sha512": 128,
}

TYPE_ALIASES = {
    "md4": "md4", "md5": "md5", "sha1": "sha1", "sha224": "sha224",
    "sha256": "sha256", "sha384": "sha384", "sha512": "sha512",
    "ripemd160": "ripemd160",
    "mysql323": "mysql1323", "mysql1323": "mysql1323", "mysql41": "mysql41",
    "mssql2000": "mssql2000", "mssql2005": "mssql2005",
    "nthash": "nthash", "lmhash": "lmhash", "ntlm": "ntlm",
}


def require_passlib(htype):
    if htype in PASSLIB_TYPES and not HAVE_PASSLIB:
        print(RR + "\n[" + WW + "!" + RR + "] " + GG + "This hash type needs 'passlib'. Install:  pip install passlib\n" + W)
        sys.exit(1)


# ---------------------------------------------------------------
# Hash hesaplama
# ---------------------------------------------------------------
def digest_line(htype, line):
    data = line.encode("utf-8", "ignore")
    if htype == "mysql1323":
        return m20.hash(line)
    if htype == "mysql41":
        return m25.hash(line).upper()
    if htype == "mssql2000":
        return ms20.hash(line).upper()
    if htype == "mssql2005":
        return ms25.hash(line).upper()
    if htype == "nthash":
        return nthash.hash(line).upper()
    if htype == "lmhash":
        return lmhash.hash(line).upper()
    if htype == "ntlm":
        return binascii.hexlify(_md4(line.encode("utf-16le"))).decode()
    if htype == "md4":
        return binascii.hexlify(_md4(data)).decode()
    h = hashlib.new(htype)
    h.update(data)
    return h.hexdigest()


def _norm(htype, hash_str):
    if htype in ("mysql1323", "ntlm"):
        return hash_str.lower()
    if htype in ("mysql41", "mssql2000", "mssql2005", "nthash", "lmhash"):
        return hash_str.upper()
    return hash_str.lower()


# Çok çekirdekli kırma için işçi (modül düzeyi: picklable)
def _chunk_worker(args):
    htype, target, chunk = args
    try:
        for line in chunk:
            if digest_line(htype, line) == target:
                return line
    except Exception:
        return "__ERR__"
    return None


def load_words(path):
    try:
        with open(path, encoding="utf-8", errors="ignore") as f:
            return [w.strip() for w in f if w.strip()]
    except OSError:
        return None


def crack_wordlist(htype, hash_str, words, workers=1, quiet=False):
    """Bulunan parolayı döndürür ya da None. Sonucu çağıran bastırır."""
    require_passlib(htype)
    target = _norm(htype, hash_str)
    total = len(words)
    if not quiet:
        print(BB + "[" + RR + "=" + BB + "] " + GG + "Loaded " + WW + str(total) + GG + " words")
        wmsg = (" (%d workers)" % workers) if workers > 1 else ""
        print(BB + "[" + WW + "*" + BB + "] " + GG + "Cracking (" + htype + ")" + wmsg + "...\n" + W)

    try:
        if workers > 1 and total >= 2000:
            cs = max(1, total // (workers * 8) + 1)
            chunks = [(htype, target, words[i:i + cs]) for i in range(0, total, cs)]
            with mp.Pool(workers) as pool:
                for res in pool.imap_unordered(_chunk_worker, chunks):
                    if res == "__ERR__":
                        pool.terminate()
                        if not quiet:
                            print(RR + "[" + WW + "!" + RR + "] " + GG + "Algorithm '" + htype + "' not available.\n" + W)
                        sys.exit(1)
                    if res:
                        pool.terminate()
                        return res
            return None
        else:
            if HAVE_PROGRESSBAR and sys.stdout.isatty() and not quiet:
                try:
                    it = progressbar.ProgressBar(max_value=total)(words)
                except Exception:
                    it = words
            else:
                it = words
            for line in it:
                try:
                    if digest_line(htype, line) == target:
                        return line
                except Exception as e:
                    if not quiet:
                        print(RR + "[" + WW + "!" + RR + "] " + GG + "Algorithm '" + htype + "' not available: " + str(e) + "\n" + W)
                    sys.exit(1)
            return None
    except KeyboardInterrupt:
        if not quiet:
            print(RR + "\n[" + WW + "!" + RR + "] " + GG + "Stopped by user.\n" + W)
        return None


# ---------------------------------------------------------------
# Banner / Info / yardımcılar
# ---------------------------------------------------------------
def banner():
    print(CC + "\n              Hash Cracker" + GG + " " + VERSION)
    print(P + "  #      #" + WW + " ##################################")
    print(P + "  #      #   ##    ####  #    # ###### #####  ")
    print(P + "  #      #  #  #  #      #    # #      #    # ")
    print(P + "  ######## #    #  ####  ###### #####  #    # ")
    print(P + "  #      # ######      # #    # #      #####  ")
    print(P + "  #      # #    # #    # #    # #      #   #  ")
    print(P + "  #      # #    #  ####  #    # ###### #    # ")
    print(WW + "  ##############[" + CC + " TheDarkRoot" + WW + " ]############## ")
    print(P + "            python3 " + os.path.basename(sys.argv[0]) + " --info\n" + W)


def info():
    print(GG + "\n 0{======================" + WW + " INFO " + GG + "=======================}0")
    print(GG + " |" + YY + " [" + CC + "=" + YY + "] " + WW + "Name     " + CC + ":" + WW + " Hasher" + GG + "                               |")
    print(GG + " |" + YY + " [" + CC + "=" + YY + "] " + WW + "Code     " + CC + ":" + WW + " Python3" + GG + "                              |")
    print(GG + " |" + YY + " [" + CC + "=" + YY + "] " + WW + "Version  " + CC + ":" + WW + " " + VERSION + GG + "                               |")
    print(GG + " |" + YY + " [" + CC + "=" + YY + "] " + WW + "Author   " + CC + ":" + WW + " TheDarkRoot" + GG + "                          |")
    print(GG + " |" + YY + " [" + CC + "=" + YY + "] " + WW + "Github   " + CC + ":" + WW + " https://github.com/TheDarkRoot" + GG + "       |")
    print(GG + " 0{===================================================}0\n")
    print(YY + " Supported types (-t): " + CC + "md4 md5 sha1 sha224 sha256 sha384 sha512")
    print(CC + "   ripemd160 mysql323 mysql41 mssql2000 mssql2005 nthash lmhash ntlm\n" + W)


def update_wordlist():
    print(YY + "\n[" + WW + "~" + YY + "]" + GG + " Updating wordlist...\n" + W)
    try:
        with urllib.request.urlopen(RAW_WORDLIST, timeout=20) as resp:
            data = resp.read()
        os.makedirs(os.path.dirname(DEFAULT_WORDLIST) or ".", exist_ok=True)
        with open(DEFAULT_WORDLIST, "wb") as f:
            f.write(data)
        print(GG + "[" + WW + "*" + GG + "] Download finished.\n" + W)
    except Exception as e:
        print(RR + "[" + WW + "!" + RR + "] " + GG + "Download failed: " + str(e) + "\n" + W)
    sys.exit()


def online_md5(hash_str):
    try:
        req = urllib.request.Request(
            "https://www.nitrxgen.net/md5db/" + hash_str,
            headers={"User-Agent": "Mozilla/5.0"},
        )
        with urllib.request.urlopen(req, timeout=10) as r:
            text = r.read().decode("utf-8", "ignore").strip()
        return text or None
    except Exception:
        return None


def _hexish(s):
    return not s.isdigit() and not s.isalpha() and s.isalnum()


def detect_type(hash_str, interactive):
    n = len(hash_str)
    if n == LEN["mysql1323"] and _hexish(hash_str):
        return "mysql1323"
    if n == LEN["mysql41"] and "*" in hash_str:
        return "mysql41"
    if n == LEN["mssql2000"] and "0x0" in hash_str:
        return "mssql2000"
    if n == LEN["mssql2005"] and "0x0" in hash_str:
        return "mssql2005"
    if n == LEN["sha224"] and _hexish(hash_str):
        return "sha224"
    if n == LEN["sha256"] and _hexish(hash_str):
        return "sha256"
    if n == LEN["sha384"] and _hexish(hash_str):
        return "sha384"
    if n == LEN["sha512"] and _hexish(hash_str):
        return "sha512"

    if n == LEN["md"] and _hexish(hash_str):
        choices = ["md4", "md5", "nthash", "lmhash", "ntlm"]
    elif n == LEN["sha1"] and _hexish(hash_str):
        choices = ["sha1", "ripemd160"]
    else:
        return None

    if not interactive:
        return None  # çağıran -t ister

    for i, c in enumerate(choices, start=1):
        print(YY + "   [" + WW + "%02d" % i + YY + "] " + CC + c)
    sel = input(BB + "[" + WW + "?" + BB + "] " + GG + "Choose hash " + YY + ">>> " + W).strip().lower()
    if sel.isdigit() and 1 <= int(sel) <= len(choices):
        return choices[int(sel) - 1]
    if sel in choices:
        return sel
    print(RR + "[" + WW + "!" + RR + "] " + GG + "Invalid choice.\n" + W)
    sys.exit(1)


def identify(hash_str):
    """Return the likely hash type(s) for hash_str without cracking it.

    Returns a list: one entry for a unique match, several for an ambiguous
    length, or an empty list when the format is not recognized.
    """
    h = hash_str.strip()
    n = len(h)
    if n == LEN["mysql1323"] and _hexish(h):
        return ["mysql1323"]
    if n == LEN["mysql41"] and "*" in h:
        return ["mysql41"]
    if n == LEN["mssql2000"] and "0x0" in h:
        return ["mssql2000"]
    if n == LEN["mssql2005"] and "0x0" in h:
        return ["mssql2005"]
    if n == LEN["sha224"] and _hexish(h):
        return ["sha224"]
    if n == LEN["sha256"] and _hexish(h):
        return ["sha256"]
    if n == LEN["sha384"] and _hexish(h):
        return ["sha384"]
    if n == LEN["sha512"] and _hexish(h):
        return ["sha512"]
    if n == LEN["md"] and _hexish(h):
        return ["md4", "md5", "nthash", "lmhash", "ntlm"]
    if n == LEN["sha1"] and _hexish(h):
        return ["sha1", "ripemd160"]
    return []


def print_identify(hash_str, quiet):
    """Print the identify() result for a single hash."""
    h = hash_str.strip()
    cands = identify(h)
    if quiet:
        print(h + ":" + (",".join(cands) if cands else "UNKNOWN"))
        return
    if not cands:
        print(RR + "[" + WW + "!" + RR + "] " + WW + h + GG + " -> unknown" + W)
    elif len(cands) == 1:
        print(BB + "[" + GG + "=" + BB + "] " + WW + h + GG + " -> " + WW + cands[0] + W)
    else:
        print(BB + "[" + YY + "?" + BB + "] " + WW + h + GG + " -> " + YY
              + " / ".join(cands) + GG + "  (ambiguous)" + W)


def crack(hash_str, htype, words, workers, quiet, interactive):
    """Tek bir hash'i kır. quiet=True ise yalnız 'hash:parola' / 'hash:NOT_FOUND' basar."""
    hash_str = hash_str.strip()
    ht = htype
    if ht is None:
        ht = detect_type(hash_str, interactive)
        if ht is None:
            if quiet:
                print(hash_str + ":UNKNOWN_TYPE")
            else:
                print(RR + "[" + WW + "!" + RR + "] " + GG + "Hash type unknown; use -t.\n" + W)
            return None

    if not quiet:
        print(BB + "[" + RR + "=" + BB + "] " + GG + "Hash type: " + WW + ht + W)
        if ht == "md5":
            print(BB + "[" + RR + "=" + BB + "] " + GG + "Trying online database..." + W)

    if ht == "md5":
        res = online_md5(hash_str.lower())
        if res:
            if quiet:
                print(hash_str + ":" + res)
            else:
                print(GG + "\n[" + WW + "=" + GG + "] Password found:")
                print(BB + "[" + GG + "*" + BB + "] " + WW + hash_str + GG + " }==> " + WW + res + "\n" + W)
            return res
        if not quiet:
            print(BB + "[" + WW + "i" + BB + "]" + RR + " Not found online, trying wordlist.\n" + W)

    start = time.time()
    found = crack_wordlist(ht, hash_str, words, workers, quiet)
    elapsed = time.time() - start

    if quiet:
        print(hash_str + ":" + (found if found else "NOT_FOUND"))
    elif found:
        print(GG + "\n\n[" + WW + "=" + GG + "] Password found:")
        print(BB + "[" + GG + "*" + BB + "] " + WW + hash_str + GG + " }==> " + WW + found + W)
        print(GG + "[" + WW + "i" + GG + "] in %.2fs\n" % elapsed + W)
    else:
        print(RR + "\n\n[" + WW + "!" + RR + "] " + GG + "Password not found. (%d words in %.2fs)\n" % (len(words), elapsed) + W)
    return found


def main():
    parser = argparse.ArgumentParser(description="Hasher - wordlist-based hash cracker.")
    parser.add_argument("-H", "--hash", help="Hash to crack (non-interactive).")
    parser.add_argument("-f", "--file", help="File with one hash per line (crack each).")
    parser.add_argument("-t", "--type", help="Hash type (see --info). Auto-detected if omitted.")
    parser.add_argument("-w", "--wordlist", default=DEFAULT_WORDLIST, help="Wordlist path.")
    parser.add_argument("-T", "--threads", type=int, default=max(1, os.cpu_count() or 1),
                        help="Worker processes for cracking (default: CPU count).")
    parser.add_argument("-q", "--quiet", action="store_true", help="Only print 'hash:password' lines.")
    parser.add_argument("-I", "--identify", action="store_true", help="Only identify the hash type(s); don't crack.")
    parser.add_argument("-i", "--info", action="store_true", help="Show info and supported types.")
    parser.add_argument("-u", "--update", action="store_true", help="Update the bundled wordlist.")
    parser.add_argument("--no-color", action="store_true", help="Disable colored output.")
    parser.add_argument("--version", action="version", version="Hasher " + VERSION)
    args = parser.parse_args()

    _setup_colors(enabled=(not args.no_color) and (not args.quiet) and sys.stdout.isatty() and sys.platform != "win32")

    if args.update:
        update_wordlist()
    if args.info:
        banner()
        info()
        return

    # Yalnız tür tespiti (kırma yok) — wordlist gerektirmez
    if args.identify:
        if not args.quiet:
            banner()
        if args.file:
            try:
                with open(args.file, encoding="utf-8", errors="ignore") as f:
                    targets = [h.strip() for h in f if h.strip()]
            except OSError:
                print(RR + "[" + WW + "!" + RR + "] " + GG + "Can't read file: " + args.file + "\n" + W)
                sys.exit(1)
        elif args.hash:
            targets = [args.hash.strip()]
        else:
            try:
                targets = [input(YY + "[" + WW + "?" + YY + "]" + GG + " Hash: " + W).strip()]
            except (EOFError, KeyboardInterrupt):
                print(RR + "\n[" + WW + "!" + RR + "] " + GG + "Exiting...\n" + W)
                return
        for h in targets:
            if h:
                print_identify(h, args.quiet)
        if not args.quiet:
            print()
        return

    htype = None
    if args.type:
        key = args.type.strip().lower()
        if key not in TYPE_ALIASES:
            print(RR + "[" + WW + "!" + RR + "] " + GG + "Unknown type '" + args.type + "'. See --info.\n" + W)
            sys.exit(1)
        htype = TYPE_ALIASES[key]

    workers = max(1, args.threads)

    if not args.quiet:
        banner()

    words = load_words(args.wordlist)
    if words is None:
        print(RR + "[" + WW + "!" + RR + "] " + GG + "Can't load wordlist: " + WW + args.wordlist + W)
        print(GG + "    Run '" + WW + os.path.basename(sys.argv[0]) + " -u" + GG + "' to download it, or use '" + WW + "-w <file>" + GG + "'.\n" + W)
        sys.exit(1)

    # Çoklu hash dosyası
    if args.file:
        try:
            with open(args.file, encoding="utf-8", errors="ignore") as f:
                hashes = [h.strip() for h in f if h.strip()]
        except OSError:
            print(RR + "[" + WW + "!" + RR + "] " + GG + "Can't read file: " + args.file + "\n" + W)
            sys.exit(1)
        for h in hashes:
            crack(h, htype, words, workers, args.quiet, interactive=False)
        return

    if args.hash:
        crack(args.hash, htype, words, workers, args.quiet, interactive=False)
        return

    # İnteraktif
    try:
        hash_str = input(YY + "[" + WW + "?" + YY + "]" + GG + " Hash: " + W)
    except (EOFError, KeyboardInterrupt):
        print(RR + "\n[" + WW + "!" + RR + "] " + GG + "Exiting...\n" + W)
        return
    crack(hash_str, htype, words, workers, args.quiet, interactive=True)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(RR + "\n[" + WW + "!" + RR + "] " + GG + "Interrupted.\n" + W)
        sys.exit(1)
