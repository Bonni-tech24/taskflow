# ADR 0001: Branching model

Status: Accepted

## Context

We ship a web service that is deployed continuously, and we also maintain
an on-premises version for two customers who stay on older releases and
cannot upgrade quickly. Security and bug fixes must reach those older
releases without forcing them to take new features.

## Decision

We use trunk-based development on main with short-lived feature branches
(merged within a day or two by pull request). When a version is shipped
to the on-premises customers, we tag it and cut a release branch
(for example release/1.4) from that tag. Fixes are made on main first and
then cherry-picked onto the supported release branches. Release branches
are deleted when the last customer on that version has upgraded.

## Alternatives considered

1. GitFlow (long-lived develop, release and hotfix branches). Rejected:
   long-lived branches diverge and cause painful merges, and it slows the
   web service, which needs to deploy often.
2. Pure trunk-based development with no release branches. Rejected: we
   would have no place to patch an older release without shipping
   unfinished work from main.
3. GitHub Flow (main plus feature branches only). Rejected for the same
   reason as 2, since it has no answer for older supported versions.
4. A separate repository or fork for the on-premises product. Rejected:
   the code would drift apart and every fix would have to be made twice
   by hand.

## Negative consequences

- Every fix to an old version needs a cherry-pick, which takes effort and
  can conflict when the code has changed a lot.
- A fix can be forgotten on one release branch, so the on-premises
  customers could miss it.
- Unfinished work on main must be hidden behind feature flags, which adds
  code and testing effort.
- CI must run on main and on every supported release branch, which costs
  more build time.
- We need discipline about tagging and about retiring old release
  branches, otherwise the number of branches to maintain keeps growing.
