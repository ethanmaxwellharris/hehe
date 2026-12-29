# hehe. / Digital edition 001

Portable, no-build static founding edition. `docs/` is the complete deployable web root. No runtime dependency, analytics, external asset requests, contact capture, storefront, or backend. Relative assets support GitHub project subpaths as well as custom domains. The site is an informational project/brand preview, not an operational business website. Outbound links go to the public source repository and to approved project URLs.

## Preview
Open `docs/index.html` or run `python -m http.server 8000 --directory docs`, then visit localhost:8000. No installation is required.

## Publish on GitHub Pages
1. Use a new dedicated repo `hehe` under the authorized account (do not reuse or overwrite other repos). If free-tier Pages is desired, make the public repository contain only this public-safe project; otherwise confirm plan availability.
2. Commit the extracted project files (the `docs` directory must be at repository root). Do not commit the original private brand boards or internal charter.
3. Settings → Pages → Build and deployment → Deploy from a branch → `main` → `/docs` → Save. `.nojekyll` bypasses Jekyll.
4. Verify the actual Pages URL, HTTPS, mobile layout, CSS/SVG requests and all nav anchors. Expected project URL for the existing account is `https://ethanmaxwellharris.github.io/hehe/` if Pages is enabled and the repo is named `hehe`. This is not a confirmed deployment.
5. Share the live URL and commit SHA. Do not buy a domain, add analytics, enable payments, or invent contact details.

GitHub Pages has restrictions on operating online businesses, commercial transactions, and commercial SaaS; use this as an informational design/project preview only. Move to a suitable commercial host before operating the business there. See https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits.

## Migration
Deploy the contents of `docs/` as a static web root on a suitable provider or a self-hosted web server. No rewrite rules, absolute asset URLs, proprietary API, or build steps required. Configure HTTPS and domain separately. Update the metadata and contact information only when verified.

## Design source
HEHE Brand Canon v1.0: archived in Drive under Active Projects / HEHE / Brand Canon v1.0. Read it before editing. `design-tokens.reference.json` is a public-safe subset for implementation reference; CSS variables are in `docs/assets/css/tokens.css`. The proposed font families use local/system fallbacks only, so actual appearance depends on installed fonts. Do not distribute font binaries without approval; establish production vector wordmark and licensed webfont strategy later. Wordmark and monogram are provisional, not approved master geometry. Ridge art is an original procedural SVG, not a photo or representation of owned land.

## Content constraints
No LLC suffix, fabricated company scale, client logos, case studies, email, street address or contact form until confirmed. The approved creative tagline is not a legal representation of formation; the footer identifies this as a brand initiative in development. Public preview only, not legal or commercial launch. Keep existing projects independent unless approved for publication. The three portfolio category cards describe ways of working rather than claiming actual subsidiaries or holdings. The selected-work entries below those cards are approved project write-ups, labeled live, private, or published as shown.

## Structure
- `docs/index.html`: semantic content and sections
- `docs/assets/css/tokens.css`: palette and typography tokens
- `docs/assets/css/site.css`: layout and responsive styles
- `docs/assets/img/`: reusable local vector imagery, favicon, and optimized selected-work screenshots
- `tests/check_site.py`: dependency-free static validation
- `design-tokens.reference.json`: reference snapshot
- `README.md`: hosting and migration

## Verification
Run `python tests/check_site.py` from the repository root. Browser checks are documented in `QA.md`.
