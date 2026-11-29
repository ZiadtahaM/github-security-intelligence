# Web Security Academy route

The PortSwigger topics that matter most for GitHub's bug bounty, in the order to do them. List read from
[portswigger.net/web-security/all-labs](https://portswigger.net/web-security/all-labs) on 2026-11-29: 279 labs in total, of which
131 are in these topics. Your own progress shows on the [Academy dashboard](https://portswigger.net/web-security/dashboard) and in Burp's **Academy** tab.

How to work through it:

1. Read the topic page first, then do every Apprentice lab (the checklist below).
2. Then do the Practitioner labs of the same topic before moving on. Expert labs are optional.
3. Solve each lab yourself, with Burp. Write one line per lab in your own notes: *what was the bug, and where could it exist on GitHub?*
4. A topic is done when all its Apprentice labs are solved and at least half of its Practitioner labs are.

| Step | Topic | Apprentice | Practitioner | Expert |
|---|---|---|---|---|
| 1 | [access-control](https://portswigger.net/web-security/access-control) | 9 | 4 | 0 |
| 2 | [authentication](https://portswigger.net/web-security/authentication) | 3 | 9 | 2 |
| 2 | [oauth](https://portswigger.net/web-security/oauth) | 1 | 4 | 1 |
| 3 | [api-testing](https://portswigger.net/web-security/api-testing) | 1 | 3 | 1 |
| 3 | [graphql](https://portswigger.net/web-security/graphql) | 1 | 4 | 0 |
| 4 | [logic-flaws](https://portswigger.net/web-security/logic-flaws) | 4 | 7 | 1 |
| 4 | [race-conditions](https://portswigger.net/web-security/race-conditions) | 1 | 4 | 1 |
| 5 | [ssrf](https://portswigger.net/web-security/ssrf) | 2 | 3 | 2 |
| 6 | [cross-site-scripting](https://portswigger.net/web-security/cross-site-scripting) | 9 | 16 | 5 |
| 7 | [csrf](https://portswigger.net/web-security/csrf) | 1 | 10 | 0 |
| 7 | [cors](https://portswigger.net/web-security/cors) | 2 | 1 | 0 |
| 8 | [file-path-traversal](https://portswigger.net/web-security/file-path-traversal) | 1 | 5 | 0 |
| 8 | [web-cache-poisoning](https://portswigger.net/web-security/web-cache-poisoning) | 0 | 9 | 4 |


## 1. Access control

Most GitHub bounties are authorization bugs: private repos, org and team roles, fine-grained tokens, GitHub Apps.

- [ ] [Unprotected admin functionality](https://portswigger.net/web-security/access-control/lab-unprotected-admin-functionality)
- [ ] [Unprotected admin functionality with unpredictable url](https://portswigger.net/web-security/access-control/lab-unprotected-admin-functionality-with-unpredictable-url)
- [ ] [User role controlled by request parameter](https://portswigger.net/web-security/access-control/lab-user-role-controlled-by-request-parameter)
- [ ] [User role can be modified in user profile](https://portswigger.net/web-security/access-control/lab-user-role-can-be-modified-in-user-profile)
- [ ] [User id controlled by request parameter](https://portswigger.net/web-security/access-control/lab-user-id-controlled-by-request-parameter)
- [ ] [User id controlled by request parameter with unpredictable user ids](https://portswigger.net/web-security/access-control/lab-user-id-controlled-by-request-parameter-with-unpredictable-user-ids)
- [ ] [User id controlled by request parameter with data leakage in redirect](https://portswigger.net/web-security/access-control/lab-user-id-controlled-by-request-parameter-with-data-leakage-in-redirect)
- [ ] [User id controlled by request parameter with password disclosure](https://portswigger.net/web-security/access-control/lab-user-id-controlled-by-request-parameter-with-password-disclosure)
- [ ] [Insecure direct object references](https://portswigger.net/web-security/access-control/lab-insecure-direct-object-references)

## 2. Authentication + OAuth

OAuth Apps, GitHub Apps, device flow, SSO and 2FA flows.

- [ ] [Username enumeration via different responses](https://portswigger.net/web-security/authentication/password-based/lab-username-enumeration-via-different-responses)
- [ ] [2fa simple bypass](https://portswigger.net/web-security/authentication/multi-factor/lab-2fa-simple-bypass)
- [ ] [Password reset broken logic](https://portswigger.net/web-security/authentication/other-mechanisms/lab-password-reset-broken-logic)
- [ ] [Oauth authentication bypass via oauth implicit flow](https://portswigger.net/web-security/oauth/lab-oauth-authentication-bypass-via-oauth-implicit-flow)

## 3. API testing + GraphQL

github.com has a big REST and GraphQL API, and field-level authorization is where bugs hide.

- [ ] [Exploiting an API endpoint using documentation](https://portswigger.net/web-security/api-testing) (Apprentice)
- [ ] [Graphql reading private posts](https://portswigger.net/web-security/graphql/lab-graphql-reading-private-posts)

## 4. Business logic + race conditions

Invitations, transfers, limits and state changes that aren't atomic.

- [ ] [Logic flaws excessive trust in client side controls](https://portswigger.net/web-security/logic-flaws/examples/lab-logic-flaws-excessive-trust-in-client-side-controls)
- [ ] [Logic flaws high level](https://portswigger.net/web-security/logic-flaws/examples/lab-logic-flaws-high-level)
- [ ] [Logic flaws inconsistent security controls](https://portswigger.net/web-security/logic-flaws/examples/lab-logic-flaws-inconsistent-security-controls)
- [ ] [Logic flaws flawed enforcement of business rules](https://portswigger.net/web-security/logic-flaws/examples/lab-logic-flaws-flawed-enforcement-of-business-rules)
- [ ] [Race conditions limit overrun](https://portswigger.net/web-security/race-conditions/lab-race-conditions-limit-overrun)

## 5. SSRF

Webhooks, importers, Pages builds and anything that fetches a URL you give it.

- [ ] [Basic ssrf against localhost](https://portswigger.net/web-security/ssrf/lab-basic-ssrf-against-localhost)
- [ ] [Basic ssrf against backend system](https://portswigger.net/web-security/ssrf/lab-basic-ssrf-against-backend-system)

## 6. XSS (reflected, stored, DOM)

Rendering of Markdown, notebooks, SVG and files under a strict CSP.

- [ ] [Html context nothing encoded](https://portswigger.net/web-security/cross-site-scripting/reflected/lab-html-context-nothing-encoded)
- [ ] [Html context nothing encoded](https://portswigger.net/web-security/cross-site-scripting/stored/lab-html-context-nothing-encoded)
- [ ] [Document write sink](https://portswigger.net/web-security/cross-site-scripting/dom-based/lab-document-write-sink)
- [ ] [Innerhtml sink](https://portswigger.net/web-security/cross-site-scripting/dom-based/lab-innerhtml-sink)
- [ ] [Jquery href attribute sink](https://portswigger.net/web-security/cross-site-scripting/dom-based/lab-jquery-href-attribute-sink)
- [ ] [Jquery selector hash change event](https://portswigger.net/web-security/cross-site-scripting/dom-based/lab-jquery-selector-hash-change-event)
- [ ] [Attribute angle brackets html encoded](https://portswigger.net/web-security/cross-site-scripting/contexts/lab-attribute-angle-brackets-html-encoded)
- [ ] [Href attribute double quotes html encoded](https://portswigger.net/web-security/cross-site-scripting/contexts/lab-href-attribute-double-quotes-html-encoded)
- [ ] [Javascript string angle brackets html encoded](https://portswigger.net/web-security/cross-site-scripting/contexts/lab-javascript-string-angle-brackets-html-encoded)

## 7. CSRF + CORS

State-changing endpoints and cross-origin API access.

- [ ] [No defenses](https://portswigger.net/web-security/csrf/lab-no-defenses)
- [ ] [Basic origin reflection attack](https://portswigger.net/web-security/cors/lab-basic-origin-reflection-attack)
- [ ] [Null origin whitelisted attack](https://portswigger.net/web-security/cors/lab-null-origin-whitelisted-attack)

## 8. Path traversal + web cache poisoning

Raw, archive and codeload endpoints, plus CDN behaviour (cache poisoning is eligible).

- [ ] [Simple](https://portswigger.net/web-security/file-path-traversal/lab-simple)
- No Apprentice labs: start with the Practitioner labs on the [topic page](https://portswigger.net/web-security/web-cache-poisoning).

## After the route

- The [Burp Suite Certified Practitioner](https://portswigger.net/web-security/certification) exam needs Practitioner-level skill. It's a good check that the route stuck.
- Read GitHub's disclosed reports on HackerOne Hacktivity and link each one to a topic above.
- Then move to the hunting loop in [phase-5-bug-bounty.md](phase-5-bug-bounty.md).
