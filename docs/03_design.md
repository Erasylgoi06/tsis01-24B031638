# T3 — Software design
Static one-page architecture: browser loads index.html, style.css, content.js and app.js; semantic sections are rendered by app.js from language dictionaries. Navigation uses native fragment links, preserving orientation across language changes. localStorage holds a supported language code; errors and invalid values fall back to English. No server-side application or database. No secrets.

Decision D1: vanilla HTML/CSS/JS rather than a framework. Benefits: minimal dependencies, simple upload to htdocs, easier review. Trade-off: manual DOM rendering and less component tooling.

Decision D2: one page rather than separate translated URLs. Benefits: same anchor positions and compact scope. Trade-off: less per-language SEO and JavaScript is needed. A future improvement is pre-rendered translations.

Decision D3: no authentication. Benefits: less attack surface and no private-data handling. Trade-off: no private gallery. Only approved public content is in scope.

Editable diagrams: diagrams/use-case.mmd, component.mmd, sitemap.mmd, wireframe-desktop.mmd, wireframe-mobile.mmd. Original layout uses a dark palette, acid-green accent, responsive grid, native buttons and keyboard focus.
