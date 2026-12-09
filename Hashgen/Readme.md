<p align="center"><a href="https://github.com/TheDarkRoot/Tdr-Tool/actions/workflows/ci.yml"><img src="https://github.com/TheDarkRoot/Tdr-Tool/actions/workflows/ci.yml/badge.svg" alt="CI"></a></p>

<p align="center"><a href="https://turkhackteam.org"><img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Banner.png" width="250"></a></p>
<h2 align="center"><b>Hashgen v2.2.0</b></h2>
<h4 align="center">Generate 45 hash types from any input.</h4>
</p>
<p align="center"><a href="center"><a href="https://t.me/TheDarkRoot"><img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Telegram.png" width="30"></a>     <a href="center"><a href="https://instagram.com/TheDarkRoot"><img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Instagram.png" width="30"></a>     <a href="center"><a href="https://twitter.com/TDarkRoot"><img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Twitter.png" width="30"></a>     <a href="https://github.com/CiKu370/hash-generator"><img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Github.png" width="30"></a></p>
</p>
<hr>
<p align="center"><a href="#Description">Description</a> &bull; <a href="#Features">Features</a> &bull; <a href="#Installation">Installation</a> &bull; <a href="#Screenshot">Screenshot</a></p>
<hr>


# Description

- Generate 45 hash types from any input.
- Developer of this software: **[@TheDarkRoot](https://github.com/TheDarkRoot)**
- Official social media accounts: [@Telegram](https://t.me/TheDarkRoot) &bull; [@Instagram](https://instagram.com/TheDarkRoot) &bull; [@Twitter](https://twitter.com/TDarkRoot) &bull; [@Github](https://github.com/TheDarkRoot)

> ***Warning: This project is created only for educational purposes and cannot be used for law violation or personal gain.
The author of this project is not responsible for any possible harm caused by the materials of this project.***

# Features

- [x] Generates **45** hash types from a single string.
- [x] Interactive and command-line (`-s`) modes.
- [x] Modern hashes: SHA3-256/512, BLAKE2b/s, and password hashes **bcrypt, Argon2, scrypt**.
- [x] `passlib` is optional — basic hashes (md5, sha*, sha3, blake2, crc32, adler32) work without it.
- [x] List of hash types:
```
[01] MySQL 3.2.3        [15] BLAKE2s           [29] PHPASS
[02] MySQL 4.1          [16] RIPEMD160         [30] CTA PBKDF2 SHA1
[03] MSSQL 2000         [17] CRC32             [31] Dlitz PBKDF2 SHA1
[04] MSSQL 2005         [18] ADLER32           [32] Atlassian PBKDF2
[05] MD4                [19] DES Crypt         [33] Django PBKDF2 SHA1
[06] MD5                [20] BSDi Crypt        [34] Django PBKDF2 SHA256
[07] SHA1               [21] BIGCrypt          [35] Grub PBKDF2
[08] SHA224             [22] Crypt16           [36] SCRAM Hash
[09] SHA256             [23] MD5 Crypt         [37] BSD nthash
[10] SHA384             [24] SHA1 Crypt        [38] Oracle11
[11] SHA512             [25] SHA256 Crypt      [39] LanManager Hash
[12] SHA3-256           [26] SHA512 Crypt      [40] Windows NT-Hash
[13] SHA3-512           [27] Sun MD5 Crypt     [41] Cisco Type 7
[14] BLAKE2b            [28] Apr MD5 Crypt     [42] FHSP
```

# Usage
```
python3 Hashgen.py                 # interactive
python3 Hashgen.py -s "mypassword" # hash a string directly
python3 Hashgen.py -I '$2b$12$...' # guess a given hash's type
python3 Hashgen.py -s "x" -o out.txt
python3 Hashgen.py --info          # list all hash types
python3 Hashgen.py --help
```

# Installation

> ***Install with pip:***
```
pip install tdr-hashgen
tdr-hashgen --help
```


> ***Quick install (one line):***
```
pkg install git python -y && git clone https://github.com/TheDarkRoot/Tdr-Tool && cd Tdr-Tool/Hashgen && pip install --upgrade passlib && python3 Hashgen.py
```

> ***Or step by step:***
```
pkg install git python -y
```
```
git clone https://github.com/TheDarkRoot/Tdr-Tool.git
```
```
cd Tdr-Tool/Hashgen;chmod +x Hashgen.py
```
```
pip install --upgrade passlib
```
```
python3 Hashgen.py
```

> ***Note:*** `passlib` is required for the crypt/pbkdf2/db hash types. Basic hashes (md5, sha*, crc32, adler32) work without it.

# Screenshot

[<img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Screenshots/Hashgen%2001.png" width=175>](https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Screenshots/Hashgen%2001.png)
[<img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Screenshots/Hashgen%2002.png" width=175>](https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Screenshots/Hashgen%2002.png)
[<img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Screenshots/Hashgen%2003.png" width=175>](https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Screenshots/Hashgen%2003.png)
