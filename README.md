# The Imagery LogicBank Studio site

One page: what Studio is, and the free Mac download. Plain files, served by GitHub Pages; nothing to build.

| | |
|---|---|
| `index.html` | the page |
| `js/rules-demo.js` | "Four sentences run this order desk": four rules worked out in the page |
| `css/themes.css` | the colours of each theme: Base (follows the computer), Light, Dark, Colorful |
| `css/site.css` | layout and type; uses the themes' tokens, holds no colours |
| `js/contact.js`, `css/contact.css` | the contact form, also asked before a DMG download; copied from `imagery-business-systems-site`, change it there |
| `vendor/bootstrap/` | Bootstrap 5.3.3 (MIT) |
| `fonts/` | Space Grotesk, Inter, JetBrains Mono (SIL Open Font License) |
| `videos/`, `js/play-once.js` | the teaser and its first picture; it starts once, after the visitor scrolls to it, and never loops |
| `downloads/` | the DMG, once it is signed, and the two guides |

Look at it locally: `python3 -m http.server` in this folder, then http://localhost:8000.

A new release: `python3 tools/set_download.py <the signed DMG> --version 0.10.0 --mac "Apple Silicon"`, look at the page, commit.
A DMG of 100 MB or more goes into a GitHub release of this repository (tag `v<version>`): the tool says so and points the button there.
Only a DMG that passed `scripts/make-mac-dmg.sh` in the Studio repository belongs here. Pictures and guides are copied from that repository's `docs/`.

If the site moves to another address, change the `og:url` and `og:image` lines in `index.html`.
