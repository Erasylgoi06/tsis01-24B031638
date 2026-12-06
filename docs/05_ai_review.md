# T7 — Agentic review (student verification pending)
The following are concrete AI-generated review findings. Decisions are proposed, not a record of student approval. Verify each before acceptance.

| ID | Suggestion | Decision | Reason | Evidence |
|---|---|---|---|---|
| R-01 | Keep semantic native buttons and pressed states | accepted (proposed) | Supports keyboard and language state | src/app.js |
| R-02 | Separate language content from DOM logic | accepted (proposed) | Reduces duplication in HTML | src/content.js, src/app.js |
| R-03 | Use textContent rather than HTML injection | accepted (proposed) | Treats translated strings as text | src/app.js |
| R-04 | Persist language unconditionally | corrected (proposed) | Storage may be unavailable; catch failure and default safely | src/app.js |
| R-05 | Add a cosmetic login to show complexity | rejected (proposed) | No private content or genuine auth requirement; unnecessary risk | src/index.html |

Release blockers: owner confirmation of content; real AI exchanges and checkpoints; deployed HTTPS checks; second-person test. Record actual review prompts, complete responses, owner decision and verification in ai/. Never present proposed decisions as independently verified by the student.
