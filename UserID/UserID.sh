#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# -*- coding: utf-8 -*-
# UserID v2.2.0 - Sosyal medyada kullanici adi arama (veri-odakli, paralel)
# Author: TheDarkRoot - https://github.com/TheDarkRoot

VERSION="v2.2.0"
MAXJOBS=15
SCRIPT_DIR="$(cd "$(dirname "$0")" 2>/dev/null && pwd)"
[ -z "$SCRIPT_DIR" ] && SCRIPT_DIR="."

setup_colors() {
  if [ "$1" = "1" ] || [ ! -t 1 ]; then
    B=""; G=""; Y=""; R=""; C=""; W=""
  else
    B=$'\033[34;1m'; G=$'\033[32;1m'; Y=$'\033[33;1m'
    R=$'\033[31;1m'; C=$'\033[36;1m'; W=$'\033[0m'
  fi
}

banner() {
  printf "%s            UserID%s %s %s\n" "$C" "$G" "$VERSION" "$W"
  printf "%s #     #  ####  ###### #####   #  #     # %s\n" "$Y" "$W"
  printf "%s #     # #      #      #    #  #  #     # %s\n" "$Y" "$W"
  printf "%s #     #  ####  #####  #    #  #  #     # %s\n" "$Y" "$W"
  printf "%s #     #      # #      #####   #  #     # %s\n" "$Y" "$W"
  printf "%s #     # #    # #      #   #   #  #     # %s\n" "$Y" "$W"
  printf "%s  #####   ####  ###### #    # ### ######  %s\n" "$Y" "$W"
  printf "%s ############[%s TheDarkRoot %s]############# %s\n\n" "$W" "$C" "$W" "$W"
}

usage() {
  cat <<USAGE
UserID $VERSION - search a username across social networks

Usage: UserID.sh [USERNAME] [options]
  -o, --output FILE   save found profiles to FILE (default: <username>.txt)
  -j, --json          output results as JSON
      --csv           output results as CSV
      --no-color      disable colored output
  -h, --help          show this help
  -v, --version       show version

Sites are loaded from sites.txt next to the script if present (editable),
otherwise from the built-in list.
USAGE
}

# Dahili yedek site listesi (sites.txt yoksa kullanilir)
SITES=(
"Instagram	https://www.instagram.com/{U}	The link you followed may be broken	0"
"Facebook	https://www.facebook.com/{U}	not found	0"
"Twitter	https://www.twitter.com/{U}	page doesn’t exist	0"
"YouTube	https://www.youtube.com/{U}	Not Found	0"
"GooglePlus	https://plus.google.com/+{U}/posts	HTTP/2 404	1"
"Reddit	https://www.reddit.com/user/{U}	HTTP/2 404	1"
"Wordpress	https://{U}.wordpress.com	Do you want to register	1"
"Pinterest	https://www.pinterest.com/{U}	?show_error	1"
"Github	https://www.github.com/{U}	404 Not Found	1"
"Gitlab	https://www.gitlab.com/{U}	404 Not Found	1"
"Tumblr	https://{U}.tumblr.com	HTTP/2 404	1"
"Flickr	https://www.flickr.com/people/{U}	Not Found	1"
"Steam	https://steamcommunity.com/id/{U}	The specified profile could not be found	1"
"Vimeo	https://vimeo.com/{U}	404 Not Found	1"
"SoundCloud	https://soundcloud.com/{U}	404 Not Found	1"
"Blogger	https://{U}.blogspot.com	HTTP/2 404	1"
"Disqus	https://disqus.com/{U}	404 NOT FOUND	1"
"Medium	https://medium.com/@{U}	HTTP/2 404	1"
"DeviantART	https://{U}.deviantart.com	HTTP/2 404	1"
"VK	https://vk.com/{U}	HTTP/2 404	1"
"About.me	https://about.me/{U}	HTTP/2 404	1"
"Imgur	https://imgur.com/user/{U}	HTTP/2 404	1"
"Flipboard	https://flipboard.com/@{U}	HTTP/2 404	1"
"SlideShare	https://slideshare.net/{U}	HTTP/2 404	1"
"Fotolog	https://fotolog.com/{U}	HTTP/2 404	1"
"Spotify	https://open.spotify.com/user/{U}	HTTP/2 404	1"
"MixCloud	https://www.mixcloud.com/{U}	error-message	1"
"Scribd	https://www.scribd.com/{U}	show_404	1"
"Badoo	https://www.badoo.com/en/{U}	404 Not Found	1"
"Patreon	https://www.patreon.com/{U}	HTTP/2 404	1"
"BitBucket	https://bitbucket.org/{U}	HTTP/2 404	1"
"DailyMotion	https://www.dailymotion.com/{U}	404 Not Found	1"
"Etsy	https://www.etsy.com/shop/{U}	HTTP/2 404	1"
"CashMe	https://cash.me/{U}	404 Not Found	1"
"Behance	https://www.behance.net/{U}	404 Not Found	1"
"GoodReads	https://www.goodreads.com/{U}	404 Not Found	1"
"Instructables	https://www.instructables.com/member/{U}	404 NOT FOUND	1"
"Keybase	https://keybase.io/{U}	404 Not Found	1"
"Kongregate	https://kongregate.com/accounts/{U}	404 Not Found	1"
"LiveJournal	https://{U}.livejournal.com	404 Not Found	1"
"AngelList	https://angel.co/{U}	404 Not Found	1"
"Last.fm	https://last.fm/user/{U}	HTTP/2 404	1"
"Dribbble	https://dribbble.com/{U}	HTTP/2 404	1"
"Codecademy	https://www.codecademy.com/{U}	HTTP/2 404	1"
"Gravatar	https://en.gravatar.com/{U}	HTTP/2 404	1"
"Pastebin	https://pastebin.com/u/{U}	location: /index	1"
"Foursquare	https://foursquare.com/{U}	404 Not Found	1"
"Roblox	https://www.roblox.com/user.aspx?username={U}	404 Not Found	1"
"Gumroad	https://www.gumroad.com/{U}	404 Not Found	1"
"Newgrounds	https://{U}.newgrounds.com	HTTP/2 404 	1"
"Wattpad	https://www.wattpad.com/user/{U}	HTTP/2 404 	1"
"Canva	https://www.canva.com/{U}	HTTP/2 404 	1"
"CreativeMarket	https://creativemarket.com/{U}	404eef72	1"
"Trakt	https://www.trakt.tv/users/{U}	HTTP/2 404 	1"
"500px	https://500px.com/{U}	404 Not Found	1"
"Buzzfeed	https://buzzfeed.com/{U}	HTTP/2 404	1"
"TripAdvisor	https://tripadvisor.com/members/{U}	HTTP/2 404	1"
"HubPages	https://{U}.hubpages.com	HTTP/2 404	1"
"Contently	https://{U}.contently.com	404 Not Found	1"
"Houzz	https://houzz.com/user/{U}	an error has occurred	1"
"Blip.fm	https://blip.fm/{U}	404 Not Found	1"
"Wikipedia	https://www.wikipedia.org/wiki/User:{U}	HTTP/2 404	1"
"HackerNews	https://news.ycombinator.com/user?id={U}	No such user	1"
"CodeMentor	https://www.codementor.io/{U}	HTTP/2 404\|404 Not Found	1"
"ReverbNation	https://www.reverbnation.com/{U}	HTTP/2 404\|404 Not Found	1"
"Designspiration	https://www.designspiration.net/{U}	HTTP/2 404\|404 Not Found	1"
"Bandcamp	https://www.bandcamp.com/{U}	HTTP/2 404\|404 Not Found	1"
"ColourLovers	https://www.colourlovers.com/love/{U}	HTTP/2 404\|404 Not Found	1"
"IFTTT	https://www.ifttt.com/p/{U}	HTTP/2 404\|404 Not Found	1"
"Ebay	https://www.ebay.com/usr/{U}	HTTP/2 404\|404 Not Found\|eBay Profile - error	1"
"Slack	https://{U}.slack.com	HTTP/2 404\|404 Not Found	1"
"OkCupid	https://www.okcupid.com/profile/{U}	HTTP/2 404\|404 Not Found	1"
"Trip	https://www.trip.skyscanner.com/user/{U}	HTTP/2 404\|404 Not Found\|HTTP/2 410	1"
"Ello	https://ello.co/{U}	HTTP/2 404\|404 Not Found	1"
"Tracky	https://tracky.com/user/{U}	profile:username	1"
"Tripit	https://www.tripit.com/people/{U}#/profile/basic-info	location: https://www.tripit.com/home	1"
"Basecamp	https://{U}.basecamphq.com/login	HTTP/2 404\|404 Not Found	1"
)

# sites.txt varsa oradan yukle (kullanici duzenleyebilir)
load_sites() {
  local sf="$SCRIPT_DIR/sites.txt" line
  [ -f "$sf" ] || return 0
  local loaded=()
  while IFS= read -r line || [ -n "$line" ]; do
    [ -z "$line" ] && continue
    case "$line" in \#*) continue;; esac
    loaded+=("$line")
  done < "$sf"
  [ "${#loaded[@]}" -gt 0 ] && SITES=("${loaded[@]}")
}

# Tek site kontrolu -> outfile'a: STATUS<TAB>name<TAB>url
check_one() {
  local entry="$1" user="$2" outfile="$3"
  local name url marker usei
  IFS=$'\t' read -r name url marker usei <<< "$entry"
  url="${url//\{U\}/$user}"
  local flags=(-s -m 15 --connect-timeout 5 -L -H "Accept-Language: en")
  [ "$usei" = "1" ] && flags+=(-i)
  local body rc
  body=$(curl "${flags[@]}" "$url" 2>/dev/null); rc=$?
  if [ "$rc" -ne 0 ] || [ -z "$body" ]; then
    printf 'ERROR\t%s\t%s\n' "$name" "$url" > "$outfile"
  elif printf '%s' "$body" | grep -q "$marker"; then
    printf 'NOTFOUND\t%s\t%s\n' "$name" "$url" > "$outfile"
  else
    printf 'FOUND\t%s\t%s\n' "$name" "$url" > "$outfile"
  fi
}

json_escape() { printf '%s' "$1" | sed 's/\\/\\\\/g; s/"/\\"/g'; }

run_all() {
  local user="$1" out="$2" fmt="$3"
  local tmp; tmp=$(mktemp -d)
  local idx=0 entry
  for entry in "${SITES[@]}"; do
    check_one "$entry" "$user" "$tmp/$(printf '%03d' "$idx")" &
    idx=$((idx+1))
    while [ "$(jobs -rp | wc -l)" -ge "$MAXJOBS" ]; do wait -n 2>/dev/null || sleep 0.05; done
  done
  wait

  : > "$out"
  local found=0 errors=0 f status name url first=1
  [ "$fmt" = "json" ] && printf '['
  for f in "$tmp"/*; do
    IFS=$'\t' read -r status name url < "$f"
    [ "$status" = "FOUND" ] && printf '%s\n' "$url" >> "$out"
    case "$status" in FOUND) found=$((found+1));; ERROR) errors=$((errors+1));; esac
    case "$fmt" in
      json)
        [ "$first" = 1 ] || printf ','
        first=0
        printf '{"name":"%s","status":"%s","url":"%s"}' \
          "$(json_escape "$name")" "$status" "$(json_escape "$url")" ;;
      csv)
        printf '%s,%s,%s\n' "$name" "$status" "$url" ;;
      *)
        case "$status" in
          FOUND)    printf '%s[%s+%s]%s %s%-16s%s %sFound!%s %s\n' "$B" "$G" "$B" "$W" "$Y" "$name" "$W" "$G" "$W" "$url" ;;
          NOTFOUND) printf '%s[%s-%s]%s %s%-16s%s %sNot Found%s\n' "$B" "$R" "$B" "$W" "$Y" "$name" "$W" "$R" "$W" ;;
          *)        printf '%s[%s!%s]%s %s%-16s%s %sError/unreachable%s\n' "$B" "$Y" "$B" "$W" "$Y" "$name" "$W" "$Y" "$W" ;;
        esac ;;
    esac
  done
  rm -rf "$tmp"
  if [ "$fmt" = "json" ]; then
    printf ']\n'
  elif [ "$fmt" = "csv" ]; then
    :
  else
    printf '\n%s[%s*%s]%s %s%d%s found, %s%d%s unreachable. Saved to %s%s%s\n' \
      "$B" "$G" "$B" "$W" "$G" "$found" "$W" "$Y" "$errors" "$W" "$C" "$out" "$W"
  fi
}

main() {
  local user="" out="" nocolor=0 fmt="human"
  while [ $# -gt 0 ]; do
    case "$1" in
      -h|--help) setup_colors 1; usage; exit 0;;
      -v|--version) echo "UserID $VERSION"; exit 0;;
      -o|--output) out="$2"; shift 2;;
      -j|--json) fmt="json"; nocolor=1; shift;;
      --csv) fmt="csv"; nocolor=1; shift;;
      --no-color) nocolor=1; shift;;
      -*) echo "Unknown option: $1"; usage; exit 1;;
      *) user="$1"; shift;;
    esac
  done
  setup_colors "$nocolor"
  load_sites
  [ "$fmt" = "human" ] && banner
  if [ -z "$user" ]; then
    [ "$fmt" != "human" ] && { echo "Username required with -j/--csv" >&2; exit 1; }
    printf '%s[%s?%s]%s Input UserID: %s' "$B" "$Y" "$B" "$C" "$Y"
    read -r user
    printf '%s' "$W"
  fi
  [ -z "$user" ] && { printf '%s[!]%s No username given.\n' "$R" "$W"; exit 1; }
  [ -z "$out" ] && out="${user}.txt"
  command -v curl >/dev/null 2>&1 || { printf '%s[!]%s curl is required.\n' "$R" "$W"; exit 1; }
  [ "$fmt" = "human" ] && printf '%s[%s*%s]%s Checking %s%s%s on %d sites...\n\n' "$B" "$Y" "$B" "$W" "$C" "$user" "$W" "${#SITES[@]}"
  run_all "$user" "$out" "$fmt"
}

trap 'printf "\n"; exit 1' INT TERM HUP
main "$@"
