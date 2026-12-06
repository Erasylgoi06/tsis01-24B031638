# T6 — Testing and security
The source commit b7d0b2a33e20d1c782248d05a946f01882267dce passed 14/14 checks on 2026-12-06 using real Chromium rendering of HTML/CSS/JS injected in memory. All four local source blob hashes were verified against GitHub. See tests.csv and evidence/test-run.txt. Direct local HTTP and file navigation were blocked in the prior test environment. Storage is mocked in this mode. Anchor checks verify targets, not actual clicks. The image-alt check is vacuous because the design has no images. Screenshots exist in the local archive and are pending upload. No hosted HTTPS, real persistence, cross-browser or second-person result is claimed.

Manual user testing with at least one other person: NOT DONE. Ask a person to switch all languages, navigate, read the project and privacy sections, and test at mobile width. Record date, observations, defects, corrections and evidence.

Before release: run the hosted browser checks, verify asset network responses, click links, inspect certificate and mixed content, check actual storage, try a second browser, test keyboard navigation and reduced motion. Review translations and professional link. No form or login, so input validation/authentication are not applicable. Inspect staged files and history for secrets. Keep source backup.

## Hosted visual checks
Owner-provided Chrome screenshots:
- hosted-desktop-ru.png: HTTPS URL, RU selected, translated hero and navigation.
- hosted-desktop-kk.png: HTTPS URL, KK selected, translated hero and navigation.
- hosted-desktop-en.png: HTTPS URL, EN selected, translated hero and navigation.
- hosted-mobile-400-kk.png: responsive emulation at 400 x 642 CSS px, KK selected, wrapped navigation and readable hero; Elements panel shows html lang="kk".
Scope: visual evidence only; not an automated hosted test. The mobile screenshot is 400 px, not 375 px. DevTools displays warning/issue counters; causes are not established. Check Console and Network before release. Actual remote bytes, full section navigation, real storage, all-language mobile behavior and second browser are not yet verified.
The four privacy-cropped PNGs have been prepared for manual upload into docs/evidence/; they are not yet committed.
