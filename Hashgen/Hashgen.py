#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
# Hashgen v2.2.1 - Hash Generator (Python 3)
# Author: TheDarkRoot - https://github.com/TheDarkRoot

from __future__ import annotations

import argparse
import hashlib
import os
import random
import sys
import zlib

__version__ = "2.2.1"
VERSION = "v" + __version__
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
RAW_SELF = "https://raw.githubusercontent.com/TheDarkRoot/Tdr-Tool/main/Hashgen/Hashgen.py"

# ---------------------------------------------------------------
# Renkler: yalnız gerçek bir terminalde (TTY) ve Windows dışında
# ---------------------------------------------------------------
# Renk degiskenleri: statik analiz icin modul duzeyinde tanimli;
# gercek degerleri _setup_colors() calisma zamaninda atar.
BB = YY = GG = WW = RR = CC = MM = B = Y = G = W = R = C = M = P = ""


def _setup_colors(enabled: bool) -> None:
    g = globals()
    names = ["BB", "YY", "GG", "WW", "RR", "CC", "MM", "B", "Y", "G", "W", "R", "C", "M"]
    if not enabled:
        for n in names:
            g[n] = ""
        g["P"] = ""
        return
    codes = {
        "BB": "34;1", "YY": "33;1", "GG": "32;1", "WW": "0;1", "RR": "31;1",
        "CC": "36;1", "MM": "35;1", "B": "34;1", "Y": "33;1", "G": "32;1",
        "W": "0;1", "R": "31;1", "C": "36;1", "M": "35;1",
    }
    for n, c in codes.items():
        g[n] = "\033[" + c + "m"
    g["P"] = random.choice([g["BB"], g["YY"], g["GG"], g["RR"], g["CC"]])


# ---------------------------------------------------------------
# md4: hashlib desteklemiyorsa passlib saf-python yedeği
# ---------------------------------------------------------------
def _md4(data: bytes) -> str:
    try:
        h = hashlib.new("md4")
        h.update(data)
        return h.hexdigest()
    except Exception:
        from passlib.crypto.digest import lookup_hash
        return lookup_hash("md4").const(data).hexdigest()


# passlib opsiyonel: yalnız crypt/db hash türleri için gerekir
try:
    from passlib.registry import get_crypt_handler
    HAVE_PASSLIB = True
except ImportError:
    HAVE_PASSLIB = False


def _enc(x: str) -> bytes:
    return x.encode("utf-8")


# Dahili (stdlib) üreticiler: dış bağımlılık yok
BUILTIN = {
    "MD4": lambda x: _md4(_enc(x)),
    "MD5": lambda x: hashlib.md5(_enc(x)).hexdigest(),
    "SHA1": lambda x: hashlib.sha1(_enc(x)).hexdigest(),
    "SHA224": lambda x: hashlib.sha224(_enc(x)).hexdigest(),
    "SHA256": lambda x: hashlib.sha256(_enc(x)).hexdigest(),
    "SHA384": lambda x: hashlib.sha384(_enc(x)).hexdigest(),
    "SHA512": lambda x: hashlib.sha512(_enc(x)).hexdigest(),
    "SHA3-256": lambda x: hashlib.sha3_256(_enc(x)).hexdigest(),
    "SHA3-512": lambda x: hashlib.sha3_512(_enc(x)).hexdigest(),
    "BLAKE2b": lambda x: hashlib.blake2b(_enc(x)).hexdigest(),
    "BLAKE2s": lambda x: hashlib.blake2s(_enc(x)).hexdigest(),
    "RIPEMD160": lambda x: hashlib.new("ripemd160", _enc(x)).hexdigest(),
    "CRC32": lambda x: "%08x" % (zlib.crc32(_enc(x)) & 0xffffffff),
    "ADLER32": lambda x: "%08x" % (zlib.adler32(_enc(x)) & 0xffffffff),
}

# passlib şemaları: (görünen ad -> passlib şema adı)
PASSLIB = {
    "MySQL 3.2.3": "mysql323",
    "MySQL 4.1": "mysql41",
    "MSSQL 2000": "mssql2000",
    "MSSQL 2005": "mssql2005",
    "DES Crypt": "des_crypt",
    "BSDi Crypt": "bsdi_crypt",
    "BIGCrypt": "bigcrypt",
    "Crypt16": "crypt16",
    "MD5 Crypt": "md5_crypt",
    "SHA1 Crypt": "sha1_crypt",
    "SHA256 Crypt": "sha256_crypt",
    "SHA512 Crypt": "sha512_crypt",
    "Sun MD5 Crypt": "sun_md5_crypt",
    "Apr MD5 Crypt": "apr_md5_crypt",
    "PHPASS": "phpass",
    "CTA PBKDF2 SHA1": "cta_pbkdf2_sha1",
    "Dlitz PBKDF2 SHA1": "dlitz_pbkdf2_sha1",
    "Atlassian PBKDF2": "atlassian_pbkdf2_sha1",
    "Django PBKDF2 SHA1": "django_pbkdf2_sha1",
    "Django PBKDF2 SHA256": "django_pbkdf2_sha256",
    "Grub PBKDF2": "grub_pbkdf2_sha512",
    "SCRAM Hash": "scram",
    "BSD nthash": "bsd_nthash",
    "Oracle11": "oracle11",
    "LanManager Hash": "lmhash",
    "Windows NT-Hash": "nthash",
    "Cisco Type 7": "cisco_type7",
    "FHSP": "fshp",
    # Modern parola hash'leri
    "bcrypt": "bcrypt",
    "Argon2": "argon2",
    "scrypt": "scrypt",
}

# Görüntüleme/üretim sırası
ORDER = [
    "MySQL 3.2.3", "MySQL 4.1", "MSSQL 2000", "MSSQL 2005",
    "MD4", "MD5", "SHA1", "SHA224", "SHA256", "SHA384", "SHA512",
    "SHA3-256", "SHA3-512", "BLAKE2b", "BLAKE2s", "RIPEMD160", "CRC32", "ADLER32",
    "DES Crypt", "BSDi Crypt", "BIGCrypt", "Crypt16", "MD5 Crypt", "SHA1 Crypt",
    "SHA256 Crypt", "SHA512 Crypt", "Sun MD5 Crypt", "Apr MD5 Crypt", "PHPASS",
    "CTA PBKDF2 SHA1", "Dlitz PBKDF2 SHA1", "Atlassian PBKDF2", "Django PBKDF2 SHA1",
    "Django PBKDF2 SHA256", "Grub PBKDF2", "SCRAM Hash", "BSD nthash", "Oracle11",
    "LanManager Hash", "Windows NT-Hash", "Cisco Type 7", "FHSP",
    "bcrypt", "Argon2", "scrypt",
]


def _hexish(s: str) -> bool:
    return bool(s) and not s.isdigit() and not s.isalpha() and s.isalnum()


def guess_type(h: str) -> list[str]:
    """Verilen bir hash'in olasi turunu bicim/uzunluktan tahmin et.

    Benzersiz esleme icin tek, belirsiz uzunluk icin birkac, taninmazsa
    bos liste dondurur.
    """
    h = h.strip()
    low = h.lower()
    if low.startswith(("$2a$", "$2b$", "$2y$")):
        return ["bcrypt"]
    if low.startswith("$argon2"):
        return ["Argon2"]
    if h.startswith("$6$"):
        return ["SHA512 Crypt"]
    if h.startswith("$5$"):
        return ["SHA256 Crypt"]
    if h.startswith("$1$"):
        return ["MD5 Crypt"]
    if h.startswith("*") and len(h) == 41 and _hexish(h[1:]):
        return ["MySQL 4.1"]
    if _hexish(h):
        return {
            16: ["MySQL 3.2.3"],
            32: ["MD5", "MD4", "Windows NT-Hash"],
            40: ["SHA1", "RIPEMD160"],
            56: ["SHA224"],
            64: ["SHA256", "SHA3-256", "BLAKE2s"],
            96: ["SHA384"],
            128: ["SHA512", "SHA3-512", "BLAKE2b"],
        }.get(len(h), [])
    return []


def compute(label: str, text: str) -> str | tuple[None, str]:
    """Bir hash üret; desteklenmiyorsa açıklayıcı bir mesaj döndür."""
    try:
        if label in BUILTIN:
            return str(BUILTIN[label](text))
        scheme = PASSLIB[label]
        if not HAVE_PASSLIB:
            return None, "passlib gerekli"
        return get_crypt_handler(scheme).hash(text)
    except Exception as e:
        return None, "Not Supported (" + str(e).split("\n")[0][:40] + ")"


def banner() -> None:
    print(CC + "\n              Hash Generator" + GG + " " + VERSION)
    print(P + "  #      #" + WW + " #########################################")
    print(P + "  #      #   ##    ####  #    #  ####  ###### #    # ")
    print(P + "  #      #  #  #  #      #    # #    # #      ##   # ")
    print(P + "  ######## #    #  ####  ###### #      #####  # #  # ")
    print(P + "  #      # ######      # #    # #  ### #      #  # # ")
    print(P + "  #      # #    # #    # #    # #    # #      #   ## ")
    print(P + "  #      # #    #  ####  #    #  ####  ###### #    # ")
    print(WW + "  #################[" + CC + " TheDarkRoot" + WW + " ]################## ")
    print(P + "              python3 " + os.path.basename(sys.argv[0]) + " --info\n" + W)


def info() -> None:
    print(GG + "\n 0{======================" + WW + " INFO " + GG + "=======================}0")
    print(GG + " |" + BB + " [" + RR + "=" + BB + "] " + WW + "Name     " + CC + ":" + WW + " Hashgen" + GG + "                              |")
    print(GG + " |" + BB + " [" + RR + "=" + BB + "] " + WW + "Code     " + CC + ":" + WW + " Python3" + GG + "                              |")
    print(GG + " |" + BB + " [" + RR + "=" + BB + "] " + WW + "Version  " + CC + ":" + WW + " " + VERSION + GG + "                               |")
    print(GG + " |" + BB + " [" + RR + "=" + BB + "] " + WW + "Author   " + CC + ":" + WW + " TheDarkRoot" + GG + "                          |")
    print(GG + " |" + BB + " [" + RR + "=" + BB + "] " + WW + "Github   " + CC + ":" + WW + " https://github.com/TheDarkRoot" + GG + "       |")
    print(GG + " 0{===================================================}0\n")
    print(BB + " [" + RR + "=" + BB + "] " + WW + str(len(ORDER)) + " supported hashes:\n")
    for i, label in enumerate(ORDER, start=1):
        print(YY + "   [" + WW + "%02d" % i + YY + "] " + CC + label)
    print(W)


def update_self() -> None:
    is_linux = os.path.exists("/proc") or sys.platform.startswith("linux")
    if not is_linux:
        print(RR + "[" + WW + "!" + RR + "] " + GG + "Update feature is only for Linux/Termux.\n" + W)
        sys.exit()
    print(GG + "[" + WW + "+" + GG + "] Downloading new version...\n" + W)
    import urllib.request
    try:
        with urllib.request.urlopen(RAW_SELF, timeout=20) as r:
            data = r.read()
        with open(os.path.join(SCRIPT_DIR, "Hashgen.py"), "wb") as f:
            f.write(data)
        print(GG + "[" + WW + "*" + GG + "] Update successfully completed!\n" + W)
    except Exception as e:
        print(RR + "[" + WW + "!" + RR + "] " + GG + "Update failed: " + str(e) + "\n" + W)
    sys.exit()


def generate(text: str) -> tuple[list, int]:
    """Tüm hash'leri üret; (etiket, değer, destekli_mi) listesi döndür."""
    width = max(len(x) for x in ORDER)
    results = []
    for i, label in enumerate(ORDER, start=1):
        res = compute(label, text)
        if isinstance(res, tuple):
            value, note = res
            results.append((i, label, note, False))
        else:
            results.append((i, label, res, True))
    return results, width


def print_results(results: list, width: int) -> None:
    for i, label, value, ok in results:
        color = W if ok else RR
        print(YY + "[" + WW + "%02d" % i + YY + "]>" + GG + label.ljust(width) + " : " + color + value + W)


def save_results(text: str, results: list, out_path: str | None = None) -> None:
    safe = "".join(c for c in text if c.isalnum() or c in (" ", "_", "-")).strip() or "hashgen"
    path = out_path or os.path.join(os.getcwd(), safe + ".txt")
    width = max(len(x) for _, x, _, _ in results)
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write("String: " + text + "\n")
            f.write("-" * 40 + "\n")
            for i, label, value, _ in results:
                f.write("[%02d] %s : %s\n" % (i, label.ljust(width), value))
        print(GG + "\n[" + WW + "+" + GG + "] Results saved as \"" + WW + path + GG + "\"" + W)
    except Exception as e:
        print(RR + "\n[" + WW + "!" + RR + "] Error saving file: " + str(e) + W)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Hashgen - generate %d types of hashes from a string." % len(ORDER),
        add_help=True,
    )
    parser.add_argument("-s", "--string", help="String to hash (non-interactive).")
    parser.add_argument("-o", "--output", help="Save results to this file.")
    parser.add_argument("-I", "--identify", metavar="HASH", help="Guess the type of a given hash instead of generating.")
    parser.add_argument("-i", "--info", action="store_true", help="Show info and hash list.")
    parser.add_argument("-u", "--update", action="store_true", help="Update Hashgen to the latest version.")
    parser.add_argument("--no-color", action="store_true", help="Disable colored output.")
    parser.add_argument("--version", action="version", version="Hashgen " + VERSION)
    args = parser.parse_args()

    _setup_colors(enabled=(not args.no_color) and sys.stdout.isatty() and sys.platform != "win32")

    if args.update:
        update_self()
    if args.info:
        banner()
        info()
        return

    if args.identify is not None:
        banner()
        h = args.identify.strip()
        cands = guess_type(h)
        if not cands:
            print(RR + "[" + WW + "!" + RR + "] " + WW + h + GG + " -> unknown\n" + W)
        elif len(cands) == 1:
            print(BB + "[" + GG + "=" + BB + "] " + WW + h + GG + " -> " + WW + cands[0] + "\n" + W)
        else:
            print(BB + "[" + YY + "?" + BB + "] " + WW + h + GG + " -> " + YY
                  + " / ".join(cands) + GG + "  (ambiguous)\n" + W)
        return

    banner()

    text = args.string
    if text is None:
        try:
            text = input(CC + "[" + WW + "~" + CC + "] " + GG + "String" + CC + ": " + W)
        except (EOFError, KeyboardInterrupt):
            print(RR + "\n[" + WW + "!" + RR + "] " + GG + "Exiting...\n" + W)
            return

    print(YY + "[" + WW + "!" + YY + "] " + GG + "Generating hashes" + CC + "..." + W)
    results, width = generate(text)
    print()
    print_results(results, width)
    print(YY + "\n[" + GG + "*" + YY + "] " + GG + "Done.\n" + W)

    if args.output:
        save_results(text, results, args.output)
    elif args.string is None:
        try:
            choice = input(CC + "[" + WW + "~" + CC + "] " + GG + "Save to file? (y/N)" + CC + ": " + W).strip().lower()
        except (EOFError, KeyboardInterrupt):
            choice = "n"
        if choice == "y":
            save_results(text, results)


if __name__ == "__main__":
    main()
