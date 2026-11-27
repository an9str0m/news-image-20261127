# The World in a Day — November 27, 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/an9str0m/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/an9str0m/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

Entry for the make.fun competition [news-image-20261127](https://make.fun/bounty/news-image-20261127)
("Sum up 27 November's world news in one image").

`main.py` copies the bundled front-page image (`entry.png`) to
`/output/entry.png`, then verifies the copy byte-for-byte with sha256.
The image is a newspaper-style front page summing up the day's top
world stories, led by the drone strike in Kuwait that killed two
Italian technicians, with Brent crude closing at $96.57 after the
IRGC said two tankers hit mines in the Strait of Hormuz, the EU
summit ending early with no deal on a €45bn loan for Ukraine, China,
Japan and the EU challenging U.S. tariffs, DR Congo Ebola cases
topping 12,000, and Thanksgiving storms cutting power to more than
900,000 homes and businesses in the eastern U.S.

The page was built by `build_entry.py`: the spot illustrations in
`assets/` were generated text-free, and every headline was typeset
programmatically so the text is perfectly legible.

Run it with:

    python3 main.py

License: MIT (see `LICENSE`).
