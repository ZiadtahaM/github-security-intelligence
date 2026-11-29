# CodeQL variant-analysis hunt — 2026-11-28

Second structured hunt for a new vulnerability to report privately (phase 4, Track B).
Honest outcome: **no clean, reportable finding.** Logged here so the next hunt starts higher up.

## Method

- Picked 11 actively-maintained self-hosted web apps (last push within ~2 weeks) that **accept
  private vulnerability reports** and **don't run CodeQL themselves**, across a range of prior-advisory
  counts (from 0 to 14) so variant analysis had both "never audited" and "recently patched" targets.
- Built 15 CodeQL databases (JS + Python) with `--build-mode=none` and ran
  `security-extended`. Triaged every result at security-severity ≥ 7.5, test files excluded.

## Targets and result

| Project | Lang | Prior advisories | Top CodeQL classes | Verdict |
|---|---|---|---|---|
| mStream | JS | 0 | request-forgery, path-injection, CSRF | SSRF fetch is size/pixel/redirect-guarded; paths gated; hardened |
| NoteDiscovery | Py | 0 | 58× path-injection | all behind `resolve()`+`relative_to` containment — false positives |
| nutritrace | JS | 0 | request-forgery | has a full SSRF guard with DNS-rebinding pinning; fixed-host APIs |
| portracker | JS | 0 | — | nothing high |
| grimoire | TS | 0 | incomplete-sanitization | extractor/import code, not a server-reachable sink |
| home-gallery | JS | 1 | url-substring, fs-race | substring check is on a trusted base URL |
| booklogr | Py | 8 | partial-ssrf | book-provider path only; fixed hosts |
| Youtarr | JS | 5 | request-forgery (Plex), hash | Plex host is user-configured by design; argv not shell |
| Warracker | Py | 5 | full-ssrf, partial-ssrf | photo fetch uses a pinned adapter + rebinding guard |
| fireshare | Py | 9 | command-line-injection ×4 | all `Popen(..., shell=False)` with arg lists — safe |
| pullmd | Py/JS | 3 | — | nothing high |

## What this confirms (again)

1. **Prior-advisory count is a poor target signal.** Projects with many advisories (fireshare 9,
   Warracker 5) have been cleaned up; projects with zero (mStream, nutritrace) are hardened by careful
   authors. The sweet spot — active, popular, *and* sloppy — is rare and mostly already picked over.
2. **CodeQL's high-severity JS/Python hits here are dominated by two false-positive shapes:**
   - path sinks that are actually behind a `realpath`/`resolve()` + containment check CodeQL doesn't model;
   - `subprocess`/`Popen` with `shell=False` and an argument list, flagged as command injection.
3. **SSRF is now commonly guarded** in this class of app, often with DNS-rebinding-safe pinned adapters
   (nutritrace, Warracker both ship one). That used to be the reliable bug.

## Next hunt — change the inputs

- Target **less-starred but server-exposed** apps (50–300 stars), or a **specific recently-patched CVE
  pattern** and grep its exact shape across many repos, rather than running the generic suite on polished apps.
- Write **custom queries** for the two false-positive shapes above so the generic noise drops out and only
  unguarded sinks remain.
- Keep the credit routes that actually work flowing: Advisory Database range corrections (Track C) and the
  ElevenLabs reports in triage (Track A).

## Second tier (2026-11-29): lower-star, server-exposed apps

To test the "change the inputs" idea, ran the same sweep on 7 smaller apps (80–260 stars, private
reporting on, no CodeQL): open-nvr, OpenGateLLM, os1, searxNcrawl, mkcertWeb, pictaria-server, ethibox
(9 more databases). Same honest outcome — **no reportable finding.**

- **open-nvr** (the best-looking target: an NVR with an SSO/admin surface) is as carefully hardened as the
  first-tier apps. Its one server-side reflective-XSS hit (`routers/sso.py`) is a false positive: the
  step-up page escapes `<`, `>`, `&` for the `<script>` JSON context and `html.escape`s the visible text —
  CodeQL just doesn't model the `.replace()` sanitizer. Its 24 partial-SSRF hits are path-only requests to
  the operator-configured camera / mediamtx hosts, by design. Its 30 path-injection hits operate on
  server-managed `cam-<uuid>` directories, not attacker free-text.
- The rest: hits in demo/example HTML (open-nvr's `examples/camera-agent`), internal tooling, or
  `jinja2 autoescape=False` on server-rendered templates with no user sink.

**Net:** 18 databases across 18 projects over two days, zero clean reportable bugs. The lower-star tier was
not meaningfully softer than the popular one — careful authors exist at every star count, and CodeQL's
generic suite on already-shipped code is dominated by the same two false-positive shapes (guarded path
sinks, `shell=False` arg-lists). The next attempt should drop the generic suite entirely and instead write
one custom query for a *specific* recently-patched CVE shape, run as multi-repo variant analysis — i.e.
hunt a known bug's siblings, not "any finding".
