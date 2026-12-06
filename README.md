# Sunday Globe — World News in One Page, Sunday 6 December 2026

[![News Image 6 Dec 2026](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![Rank](https://make.fun/badge/news-image-20261206/aldisahreva28-tech/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![Reward](https://make.fun/badge/news-image-20261206/aldisahreva28-tech/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

Entry for the make.fun bounty [news-image-20261206](https://make.fun/bounty/news-image-20261206):
"Sum up 6 December's world news in one image".

## The image

`main.py` draws a newspaper front page — **The Sunday Globe** — 1024×1024,
summing up six stories from Sunday 6 December 2026: a lead story, four
stories in a grid, and a closing strip, each with its own drawn illustration,
headline and short text, so the day's news can be read from the image alone.
The program uses only the Python standard library plus Pillow, makes no
network calls, and is fully deterministic: two runs write byte-identical PNGs.

## Stories in the image

1. **Pakistan — Siege ends at Reko Diq mine: 8 hostages dead.**
   Militants stormed Barrick's copper-gold mine in Balochistan; all seven
   attackers were killed and eight hostages died (one Australian, two South
   Africans, five Pakistanis). Operations suspended.
   Sources: Reuters, CNN, AP.
2. **Northern Cyprus — Cyprus votes for a new parliament.**
   Voters elect all 50 Assembly seats and local councils together for the
   first time; the centre-left CTP is tipped to win.
   Sources: Cyprus News Agency, The Levant Files, Wikipedia.
3. **Abu Dhabi — F1 finale: Hadjar on maiden pole.**
   Isack Hadjar takes his first pole for the season-ending Abu Dhabi Grand
   Prix; Kimi Antonelli is already world champion.
   Sources: RNT Motorsports, Formula 1 / Reuters.
4. **Lebanon — Beirut unrest enters its fifth day.**
   Hezbollah vows more protests over an explosives-case referral, as
   supporters block Beirut roads.
   Sources: Dateline Wire, Vocemundi.
5. **China — Tunnel fire kills 26 in China.**
   A truck caught fire in a Fujian expressway tunnel late on Friday;
   26 people were killed.
   Sources: Chinese state media via Reuters / AP, WH News.
6. **Belfast — Euro 2028 qualifying draw tonight.**
   54 nations drawn into 12 groups at the International Convention Centre.
   Source: UEFA.

## How to run

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png (1024x1024 PNG, deterministic)
```

## Verification

Two consecutive runs produce byte-identical output:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/news6a python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/news6b python3 main.py
sha256sum /tmp/news6a/entry.png /tmp/news6b/entry.png
# ec3c577e2496641bc2a62d15026b556d923e7a1cdc89c8097df5fa0be6074bf5 (both)
```

Image: 1024×1024 PNG, 114,545 bytes (under the 1 MiB limit).
