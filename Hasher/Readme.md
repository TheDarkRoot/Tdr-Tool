<p align="center"><a href="https://github.com/TheDarkRoot/Tdr-Tool/actions/workflows/ci.yml"><img src="https://github.com/TheDarkRoot/Tdr-Tool/actions/workflows/ci.yml/badge.svg" alt="CI"></a></p>

<p align="center"><a href="https://turkhackteam.org"><img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Banner.png" width="250"></a></p>
<h2 align="center"><b>Hasher 2.2.0</b></h2>
<h4 align="center">Hash cracker and identifier — auto-detects and cracks 15 hash types using wordlists.</h4>
</p>
<p align="center"><a href="center"><a href="https://t.me/TheDarkRoot"><img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Telegram.png" width="30"></a>     <a href="center"><a href="https://instagram.com/TheDarkRoot"><img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Instagram.png" width="30"></a>     <a href="center"><a href="https://twitter.com/TDarkRoot"><img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Twitter.png" width="30"></a>     <a href="https://github.com/TheDarkRoot/Tdr-Tool"><img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Github.png" width="30"></a></p>
</p>
<hr>
<p align="center"><a href="#Description">Description</a> &bull; <a href="#Features">Features</a> &bull; <a href="#Installation">Installation</a> &bull; <a href="#Screenshot">Screenshot</a></p>
<hr>


# Description

- Hash cracker and identifier — auto-detects and cracks 15 hash types using wordlists.
- Developer of this software: **[@TheDarkRoot](https://github.com/TheDarkRoot)**
- Official social media accounts: [@Telegram](https://t.me/TheDarkRoot) &bull; [@Instagram](https://instagram.com/TheDarkRoot) &bull; [@Twitter](https://twitter.com/TDarkRoot) &bull; [@Github](https://github.com/TheDarkRoot)

> ***Warning: This project is created only for educational purposes and cannot be used for law violation or personal gain.
The author of this project is not responsible for any possible harm caused by the materials of this project.***

# Features

- [x] Auto detect hash.
- [x] Supports Windows and Linux platforms.
- [x] Fast decrypt.
- [x] List of supported hashes:
```
- md4
- md5
- sha1
- sha224
- sha256 
- sha384
- sha512
- ripemd160
- whirlpool
- mysql 3.2.3
- mysql 4.1
- mssql2000
- mssql2005
- nthash
- lmhash
- ntlm hash
``` 

# Installation

> ***Install with pip:***
```
pip install tdr-hasher
tdr-hasher --help
```


> ***Quick install (one line):***
```
pkg install git python -y && git clone https://github.com/TheDarkRoot/Tdr-Tool && cd Tdr-Tool/Hasher && pip install --upgrade passlib progressbar2 && python3 Hasher.py
```

> ***Or step by step:***
```
pkg install git python -y
```
```
git clone https://github.com/TheDarkRoot/Tdr-Tool.git
```
```
cd Tdr-Tool/Hasher;chmod +x Hasher.py
```
```
pip install --upgrade passlib progressbar2
```
```
python3 Hasher.py
```

> ***Note:*** `passlib` and `progressbar2` are optional — common hashes (md5, sha1, sha224, sha256, sha384, sha512, ripemd160) work without them. They are only required for mysql/mssql/nthash/lmhash types.

# Usage
```
python3 Hasher.py                          # interactive
python3 Hasher.py -H <hash>                # auto-detect type and crack
python3 Hasher.py -H <hash> -t md5         # specify type
python3 Hasher.py -I -H <hash>             # identify type only (no crack)
python3 Hasher.py -b -H <hash> -t md5 --charset digits --max-len 6   # brute-force
python3 Hasher.py -H <hash> -t sha256 -w mylist.txt   # custom wordlist
python3 Hasher.py -H <hash> -t sha256 -T 8 # use 8 worker processes (faster)
python3 Hasher.py -f hashes.txt -t md5 -q  # crack many hashes, quiet (hash:password)
python3 Hasher.py -u                       # update bundled wordlist
python3 Hasher.py --info | --help
```

# Screenshot

[<img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Screenshots/Hasher%2001.png" width=175>](https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Screenshots/Hasher%2001.png)
[<img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Screenshots/Hasher%2002.png" width=175>](https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Screenshots/Hasher%2002.png)
