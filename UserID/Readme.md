<p align="center"><a href="https://github.com/TheDarkRoot/Tdr-Tool/actions/workflows/ci.yml"><img src="https://github.com/TheDarkRoot/Tdr-Tool/actions/workflows/ci.yml/badge.svg" alt="CI"></a></p>

<p align="center"><a href="https://turkhackteam.org"><img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Banner.png" width="250"></a></p>
<h2 align="center"><b>UserID v2.2.0</b></h2>
<h4 align="center">Search for usernames on more than 75 social media.</h4>
</p>
<p align="center"><a href="center"><a href="https://t.me/TheDarkRoot"><img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Telegram.png" width="30"></a>     <a href="center"><a href="https://instagram.com/TheDarkRoot"><img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Instagram.png" width="30"></a>     <a href="center"><a href="https://twitter.com/TDarkRoot"><img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Twitter.png" width="30"></a>     <a href="https://github.com/xHak9x/finduser"><img src="https://raw.githubusercontent.com/TheDarkRoot/FileStore/master/Images/TheDarkRoot/Github.png" width="30"></a></p>
</p>
<hr>
<p align="center"><a href="#Description">Description</a> &bull; <a href="#Features">Features</a> &bull; <a href="#Installation">Installation</a> &bull; <a href="#Screenshot">Screenshot</a></p>
<hr>


# Description

- Search for usernames on more than 75 social media.
- Developer of this software: **[@TheDarkRoot](https://github.com/TheDarkRoot)**
- Official social media accounts: [@Telegram](https://t.me/TheDarkRoot) &bull; [@Instagram](https://instagram.com/TheDarkRoot) &bull; [@Twitter](https://twitter.com/TDarkRoot) &bull; [@Github](https://github.com/TheDarkRoot)

> ***Warning: This project is created only for educational purposes and cannot be used for law violation or personal gain.
The author of this project is not responsible for any possible harm caused by the materials of this project.***

# Features

- [x] Supports Linux platform.
- [x] Open Source. Can be added to social media.
- [x] List of Social Media:
```
[01] > Instagram
[02] > Facebook
[03] > Twitter
[04] > YouTube
[05] > GooglePlus
[06] > Reddit
[07] > Wordpress
[08] > Pinterest
[09] > Github
[10] > Gitlab
[11] > Tumblr
[12] > Flickr
[13] > Steam
[14] > Vimeo
[15] > SoundCloud
[16] > Blogger
[17] > Disqus
[18] > Medium
[19] > DeviantART
[20] > VK
[21] > About.me
[22] > Imgur
[23] > FlipBoard
[24] > SlideShare
[25] > Fotolog
[26] > Spotify
[27] > MixCloud
[28] > Scribd
[29] > Badoo
[30] > Patreon
[31] > BitBucket
[32] > DailyMotion
[33] > Etsy
[34] > CashMe
[35] > Behance
[36] > GoodReads
[37] > Instructables
[38] > KeyBase
[39] > Kongregate
[40] > Livejournal
[41] > AngelList
[42] > Last.fm
[43] > Dribbble
[44] > Codecademy
[45] > Gravatar
[46] > Pastebin
[47] > Foursquare
[48] > Roblox
[49] > Gumroad
[50] > Newgrounds
[51] > Wattpad
[52] > Canva
[53] > CreativeMarket
[54] > Trakt
[55] > 500px
[56] > Buzzfeed
[57] > TripAdvisor
[58] > HubPages
[59] > Contently
[60] > Houzz
[61] > Blip.fm
[62] > Wikipedia
[63] > HackerNews
[64] > CodeMentor
[65] > ReverbNation
[66] > Designspiration
[67] > Bandcamp
[68] > ColourLovers
[69] > IFTTT
[70] > Ebay
[71] > Slack
[72] > OkCupid
[73] > Trip
[74] > Ello
[75] > Tracky
[76] > Tripit
[77] > Basecamp
```

# Installation

> ***Quick install (one line):***
```
pkg install git curl -y && git clone https://github.com/TheDarkRoot/Tdr-Tool && cd Tdr-Tool/UserID && bash UserID.sh
```

> ***Or step by step:***
```
pkg install git curl -y
```
```
git clone https://github.com/TheDarkRoot/Tdr-Tool.git
```
```
cd Tdr-Tool/UserID;chmod +x UserID.sh
```
```
bash UserID.sh
```

> ***Note:*** Requires `bash` and `curl`. No other dependencies.

# Usage
```
bash UserID.sh                 # interactive
bash UserID.sh johndoe         # search directly
bash UserID.sh johndoe -o result.txt
bash UserID.sh johndoe -j      # JSON output
bash UserID.sh johndoe --csv   # CSV output
bash UserID.sh --help
```
Scans the sites in parallel. Found profiles are saved to `<username>.txt` (or `-o FILE`).
Edit **`sites.txt`** (next to the script) to add/remove sites without touching the code.

