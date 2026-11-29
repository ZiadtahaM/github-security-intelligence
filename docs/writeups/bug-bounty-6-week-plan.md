# Bug bounty — a realistic 6-week run-up

A time-boxed schedule on top of the lab checklist in [`../academy-route.md`](../academy-route.md) and the
toolchain in [`../phase-5-bug-bounty.md`](../phase-5-bug-bounty.md). The goal of these six weeks is **not**
a bounty — it is to be able to recognise an access-control bug on github.com when you see one. The badge
comes from one valid report after that, and that takes as long as it takes.

Budget ~5 hours a week. If a week slips, the schedule slips — don't skip the gate at the end of each block.

| Week | Focus | Done when |
|---|---|---|
| 1 | **Setup + Access control (Apprentice)** | Burp proxying your own traffic; all 9 access-control Apprentice labs solved |
| 2 | **Access control (Practitioner) + IDOR** | ≥ 2 Practitioner access-control labs; you can explain an IDOR in one sentence |
| 3 | **Authentication + OAuth** | All auth Apprentice labs + the OAuth implicit-flow bypass; map each to a GitHub flow |
| 4 | **API + GraphQL** | The API-doc lab + GraphQL private-posts + access-control labs; you can read GitHub's GraphQL in Burp |
| 5 | **SSRF + Access-control recap** | SSRF Apprentice labs; re-read your week-1–2 notes against GitHub's webhook/import features |
| 6 | **Read real reports + first recon** | 10 disclosed GitHub reports on HackerOne Hacktivity mapped to a topic; test org + accounts created |

## The two gates that matter

**End of week 2 — the access-control gate.** Access control is where most GitHub bounties live. Before
moving on, you should be able to look at any request in Burp and ask, without thinking: *what happens if
the other role sends this?* If you can't, repeat week 2.

**End of week 6 — the recon gate.** Before you touch github.com:

1. `uv run ghsi h1 rules` — read the whole list, especially the ineligible classes (don't waste a week on
   rate-limiting or user-enumeration).
2. Create the test accounts and org (private window; the `@wearehackerone.com` alias is in
   [`../phase-5-bug-bounty.md`](../phase-5-bug-bounty.md)).
3. Pick **one** feature and a role matrix — not "github.com". Example: *organisation member vs. outside
   collaborator vs. fine-grained PAT*, applied to **one** resource type (a private repo's issues, say).
4. `uv run ghsi h1 check <host>` every host before it goes in Burp's Target scope.

## Week 1 in detail (so there's no "where do I start")

1. Open Burp (Professional via the Black Friday offer, or Community). Proxy tab → open Burp's browser →
   visit a site → confirm requests appear in HTTP history.
2. In Burp's **Academy** tab, sign in to your PortSwigger account so lab progress is tracked.
3. Work down the Access control section of [`../academy-route.md`](../academy-route.md), top to bottom.
4. For each solved lab, write one line: *the bug, and where the same shape could exist on GitHub.* Those
   notes are what turn into real test ideas in week 6 — they matter more than the lab solves themselves.

## Honest expectation

GitHub is one of the most-tested bounty programs in the world. Months is normal, and a "no reproducible
impact" close is the common outcome even for real-feeling bugs. The parallel win is that every one of these
skills also sharpens the CodeQL and advisory-correction work, which produce credits on a shorter clock.
See [`silent-vulnerable-releases.md`](silent-vulnerable-releases.md) for the route that pays while you train.
