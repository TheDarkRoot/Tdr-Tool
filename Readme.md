<p align="center"><a href="https://turkhackteam.org"><img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Banner.png" width="250"></a></p>

<h2 align="center"><b>Tdr-Tool 1.2.7.0.0.1</b></h2>
<h4 align="center">TheDarkRoot tool pack — four terminal tools under one menu, for Termux &amp; Linux.</h4>

<p align="center">
  <a href="https://github.com/TheDarkRoot/Tdr-Tool/actions/workflows/tests.yml"><img src="https://github.com/TheDarkRoot/Tdr-Tool/actions/workflows/tests.yml/badge.svg" alt="tests"></a>
  <a href="https://github.com/TheDarkRoot/Tdr-Tool/releases/latest"><img src="https://img.shields.io/github/v/release/TheDarkRoot/Tdr-Tool?label=release" alt="release"></a>
  <img src="https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-blue" alt="python">
  <img src="https://img.shields.io/badge/platform-Termux%20%7C%20Linux-informational" alt="platform">
  <img src="https://img.shields.io/badge/shell-Bash%20%7C%20Python-4EAA25?logo=gnubash&logoColor=white" alt="shell">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/TheDarkRoot/Tdr-Tool" alt="license"></a>
</p>

<p align="center">
  <a href="https://t.me/TheDarkRoot"><img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Telegram.png" width="30"></a>&nbsp;&nbsp;&nbsp;
  <a href="https://instagram.com/TheDarkRoot"><img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Instagram.png" width="30"></a>&nbsp;&nbsp;&nbsp;
  <a href="https://twitter.com/TDarkRoot"><img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Twitter.png" width="30"></a>&nbsp;&nbsp;&nbsp;
  <a href="https://github.com/TheDarkRoot"><img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Github.png" width="30"></a>
</p>

<hr>
<p align="center">
  <a href="#description">Description</a> &bull;
  <a href="#installation">Installation</a> &bull;
  <a href="#usage">Usage</a> &bull;
  <a href="#tools">Tools</a> &bull;
  <a href="#tests">Tests</a> &bull;
  <a href="#updating">Updating</a> &bull;
  <a href="#standalone-use">Standalone</a>
</p>
<hr>

# Description

- **Tdr-Tool** is a single toolkit that bundles four independent command-line tools behind one menu, tuned for **Termux** and **Linux**.
- Launch any tool straight from the menu; closing a tool returns you to the menu. Each tool is **also fully standalone** — enter its folder and run it on its own.
- Zero lock-in: the four programs (**Hasher, Hashgen, Tertext, UserID**) live in their own folders with their own docs, tests and (for the Python tools) packaging.
- Developer: **[@TheDarkRoot](https://github.com/TheDarkRoot)** — [Telegram](https://t.me/TheDarkRoot) · [Instagram](https://instagram.com/TheDarkRoot) · [Twitter](https://twitter.com/TDarkRoot)

> ***Warning: Created for educational and personal use only. The author is not responsible for any misuse.***

# Installation

**Termux / Linux (one line):**
```
pkg install git python -y && git clone https://github.com/TheDarkRoot/Tdr-Tool && cd Tdr-Tool && bash Tdr-Tool.sh
```

**Debian/Ubuntu:**
```
sudo apt install git python3 -y && git clone https://github.com/TheDarkRoot/Tdr-Tool.git && cd Tdr-Tool && bash Tdr-Tool.sh
```

On first run, Tdr-Tool offers to install the packages the tools need (python, passlib, argon2/bcrypt, curl, …).

# Usage

Run the menu and pick a tool:
```
bash Tdr-Tool.sh
```

Or call a tool directly from the command line (menuless), passing its own arguments through:
```
bash Tdr-Tool.sh hasher  -H <hash> -w Hasher/Wordlist.txt
bash Tdr-Tool.sh hashgen -s "TheDarkRoot"
bash Tdr-Tool.sh tertext -l "kitap" -s
bash Tdr-Tool.sh userid  TheDarkRoot --json
```

| Menu | Action |
|---|---|
| `1` | Run **Hasher** |
| `2` | Run **Hashgen** |
| `3` | Run **Tertext** |
| `4` | Run **UserID** |
| `X` | Update everything (`git pull`) |

# Tools

## 🔓 Hasher — `v2.3.0`
Wordlist-based **hash cracker &amp; identifier**.

- **Auto-detects** the hash type from its length/format (or force with `-t`).
- **Identify only** (no cracking) with `-I/--identify` — prints the likely type(s).
- Crack a single hash (`-H`) or a **file of hashes** (`-f`, one per line).
- **Multiprocessing** cracking (`-T`, defaults to CPU count).
- **Brute-force** mode (`-b`) with charset presets (`--charset digits/lower/upper/alpha/alnum/all` or literal chars) and `--min-len`/`--max-len`.
- **15 supported types:** `md4 md5 sha1 sha224 sha256 sha384 sha512 ripemd160 mysql323 mysql41 mssql2000 mssql2005 nthash lmhash ntlm`
- Bundled `Wordlist.txt`; refresh it any time with `-u`.

```
python3 Hasher.py -H 5f4dcc3b5aa765d61d8327deb882cf99 -w Wordlist.txt
python3 Hasher.py -I -H 5f4dcc3b5aa765d61d8327deb882cf99   # identify type only
python3 Hasher.py -b -H <md5> -t md5 --charset digits --max-len 6   # brute-force
python3 Hasher.py -f hashes.txt -t md5 -q        # quiet: only hash:password
python3 Hasher.py -i                             # info + supported types
```
Flags: `-H/--hash -f/--file -t/--type -I/--identify -b/--brute --charset --min-len --max-len -w/--wordlist -T/--threads -q/--quiet -i/--info -u/--update --no-color --version`
Dependencies: `passlib`, `progressbar2`.

## 🧮 Hashgen — `v2.2.1`
**Hash generator** — turns any string into **45 hash types** at once.

- One input → MD5/SHA family, SHA-3, BLAKE2, keyed and crypt schemes, and more.
- **Identify** a given hash's likely type with `-I/--identify <hash>`.
- Save the full table with `-o`; self-update with `-u`.

```
python3 Hashgen.py -s "TheDarkRoot"
python3 Hashgen.py -I '$2b$12$...'               # guess a hash's type
python3 Hashgen.py -s "secret" -o hashes.txt
python3 Hashgen.py -i                            # info + full hash list
```
Flags: `-s/--string -I/--identify -o/--output -i/--info -u/--update --no-color --version`
Dependencies: `passlib`, `bcrypt`, `argon2-cffi`.

## 🔤 Tertext — `v2.2.2`
**Word finder** — lists every word you can build from a set of letters.

- Wildcards with `?` (e.g. `kita?`), minimum length (`-m`), repeat letters (`-r`).
- **Crossword pattern** with `-p/--pattern` — fixed letters + `_` blanks (e.g. `k_t_p`).
- **Scrabble scoring** with `-s` (sorts by score). **Turkish-aware** letter handling (I↔ı).
- Bundled `wordlist.txt`; update it with `-u`.

```
python3 Tertext.py -l "kitap"                    # interactive-free, from letters
python3 Tertext.py -p "k_t_p"                    # crossword: 5-letter k_t_p
python3 Tertext.py -l "kitap" -m 4 -s            # min length 4, by Scrabble score
python3 Tertext.py                               # interactive mode
```
Flags: `-l/--letters -p/--pattern -m/--min -w/--wordlist -s/--score -r/--repeat -u/--update --no-color --version`
Dependencies: none (Python standard library only).

## 🔎 UserID — `v2.2.0`
**Username OSINT** — checks a handle across **88 sites** in parallel.

- Editable site list in `sites.txt` (falls back to a built-in list if missing).
- Export results as plain text (`-o`), **JSON** (`-j`) or **CSV** (`--csv`).

```
bash UserID.sh TheDarkRoot
bash UserID.sh TheDarkRoot -o found.txt
bash UserID.sh TheDarkRoot --json
```
Flags: `-o/--output -j/--json --csv --no-color -h/--help -v/--version`
Dependencies: `curl` (+ coreutils).

# Tests

Each tool carries its own test suite.

| Tool | Framework | Tests |
|---|---|---|
| Hasher | pytest | 14 |
| Hashgen | pytest | 10 |
| Tertext | pytest | 8 |
| UserID | bats | ✓ |

```
# Python tools
cd Hasher && python3 -m pytest -q
cd Hashgen && python3 -m pytest -q
cd Tertext && python3 -m pytest -q

# UserID (needs bats)
cd UserID && bats tests/userid.bats
```

Linting & types (dev): each Python tool ships a `ruff.toml` (run `ruff check .`) and a `[tool.mypy]` config (run `mypy <Tool>.py`) — all three pass clean.

# Updating

- **From the menu:** press `X` to `git pull` the whole toolkit.
- **Per tool:** Hasher/Tertext refresh their word lists with `-u`; Hashgen self-updates with `-u` (all pull from this repo).

# Standalone use

Every tool runs on its own, no menu required:
```
cd Hasher   && python3 Hasher.py -H <hash> -w Wordlist.txt
cd Hashgen  && python3 Hashgen.py -s "text"
cd Tertext  && python3 Tertext.py -l "letters"
cd UserID   && bash UserID.sh <username>
```
The Python tools are also pip-installable from their own folder:
```
cd Hasher && pip install .     # same for Hashgen / Tertext
```

<hr>
<p align="center"><i>⚡ Small, fast tools that feel at home in a terminal — by <a href="https://github.com/TheDarkRoot">TheDarkRoot</a>.</i></p>
