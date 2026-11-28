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
