# The Imagery LogicBank Studio site

One page: what Studio is, and the free Mac download. Plain files, served by GitHub Pages; nothing to build.

| | |
|---|---|
| `index.html` | the page |
| `css/themes.css` | the colours of each theme: Base (follows the computer), Light, Dark, Colorful |
| `css/site.css` | layout and type; uses the themes' tokens, holds no colours |
| `vendor/bootstrap/` | Bootstrap 5.3.3 (MIT) |
| `fonts/` | Space Grotesk, Inter, JetBrains Mono (SIL Open Font License) |
| `downloads/` | the DMG, once it is signed, and the two guides |

Look at it locally: `python3 -m http.server` in this folder, then http://localhost:8000.

A new release: `python3 tools/set_download.py <the signed DMG> --version 0.9.0 --mac "Apple Silicon"`, look at the page, commit.
Only a DMG that passed `scripts/make-mac-dmg.sh` in the Studio repository belongs here. Pictures and guides are copied from that repository's `docs/`.

If the site moves to another address, change the `og:url` and `og:image` lines in `index.html`.
