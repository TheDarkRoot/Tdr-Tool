<p align="center"><a href="https://github.com/TheDarkRoot/Tdr-Tool/actions/workflows/ci.yml"><img src="https://github.com/TheDarkRoot/Tdr-Tool/actions/workflows/ci.yml/badge.svg" alt="CI"></a></p>

<p align="center"><a href="https://turkhackteam.org"><img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Banner.png" width="250"></a></p>
<h2 align="center"><b>Tertext v2.2.0</b></h2>
<h4 align="center">Program for creating words from letters.</h4>
</p>
<p align="center"><a href="center"><a href="https://t.me/TheDarkRoot"><img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Telegram.png" width="30"></a>     <a href="center"><a href="https://instagram.com/TheDarkRoot"><img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Instagram.png" width="30"></a>     <a href="center"><a href="https://twitter.com/TDarkRoot"><img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Twitter.png" width="30"></a>     <a href="https://github.com/CiKu370/hash-generator"><img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Github.png" width="30"></a></p>
</p>
<hr>
<p align="center"><a href="#Description">Description</a> &bull; <a href="#Features">Features</a> &bull; <a href="#Installation">Installation</a> &bull; <a href="#Screenshot">Screenshot</a></p>
<hr>


# Description

- Program for creating words from letters.
- Developer of this software: **[@TheDarkRoot](https://github.com/TheDarkRoot)**
- Official social media accounts: [@Telegram](https://t.me/TheDarkRoot) &bull; [@Instagram](https://instagram.com/TheDarkRoot) &bull; [@Twitter](https://twitter.com/TDarkRoot) &bull; [@Github](https://github.com/TheDarkRoot)

> ***Warning: This project is created only for educational purposes and cannot be used for law violation or personal gain.
The author of this project is not responsible for any possible harm caused by the materials of this project.***

# Features

- [x] Supports Linux platform.
- [x] Create words from letters.
- [x] Current capabilities:
```
[01] > Can be used without internet.
[02] > Works depending on the word list.
[03] > The current word list consists of Turkish words.
```

# Installation

> ***Install with pip:***
```
pip install tdr-tertext
tdr-tertext --help
```


> ***Quick install (one line):***
```
pkg install git python -y && git clone https://github.com/TheDarkRoot/Tdr-Tool && cd Tdr-Tool/Tertext && python3 Tertext.py
```

> ***Or step by step:***
```
pkg install git python -y
```
```
git clone https://github.com/TheDarkRoot/Tdr-Tool.git
```
```
cd Tdr-Tool/Tertext;chmod +x Tertext.py
```
```
python3 Tertext.py
```

> ***Note:*** No external dependencies — only Python 3 standard library.

# Usage
```
python3 Tertext.py                 # interactive
python3 Tertext.py -l kitap        # tek seferde bul
python3 Tertext.py -l kita?        # joker (?) = herhangi bir harf
python3 Tertext.py -p k_t_p        # capraz-bulmaca kalibi (_ = herhangi harf)
python3 Tertext.py -l kitap -s     # Scrabble puanina gore sirala
python3 Tertext.py -l abc -r       # her harf birden cok kez kullanilabilir
python3 Tertext.py -l kitap -m 4   # minimum uzunluk
python3 Tertext.py --help
```

# Screenshot

[<img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Screenshots/Tertext%2001.png" width=175>](https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Screenshots/Tertext%2001.png)
[<img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Screenshots/Tertext%2002.png" width=175>](https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Screenshots/Tertext%2002.png)
[<img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Screenshots/Tertext%2003.png" width=175>](https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Screenshots/Tertext%2003.png)
