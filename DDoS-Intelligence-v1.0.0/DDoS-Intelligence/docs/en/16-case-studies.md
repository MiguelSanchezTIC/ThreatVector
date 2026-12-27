# Fictional case studies

[Contents](README.md) · [Previous](15-ethics-and-law.md) · [Next](17-faq-glossary.md)

[English](../en/16-case-studies.md) · [Deutsch](../de/16-case-studies.md) · [Tetun](../tet/16-case-studies.md)

These are invented practice scenarios, not descriptions of real victims.

## A — Gaming host loses connectivity
Players across several networks disconnect. Host CPU is normal, provider edge shows a congested path and packet loss. The coordinator opens a provider ticket, confirms protection coverage for the game protocol, and shares timestamps and graphs privately. Availability returns after provider intervention. Lesson: a local CPU reading cannot rule out upstream congestion.

## B — Web application becomes slow
Requests are slow and errors rise, while inbound link usage remains normal. The database pool is exhausted. A recent release changed a query. The application owner rolls back the release and reviews caching and dependency limits. Lesson: a server-side problem can resemble application-layer DDoS; confirm the alternative explanation.

## C — Residential connection suffers latency
A household reports high latency during live gaming. The router WAN link is saturated by a scheduled cloud backup from a family device. Pausing the approved backup restores service. Lesson: compare client, router and provider observations before labeling an incident malicious.

## D — Multiple symptoms
A business notices an upstream mitigation event and elevated login errors. The incident lead coordinates network recovery and separately assigns an authentication review. Logs are retained; users receive factual updates without naming suspects. Lesson: availability and account security need parallel attention.

For each case, write a hypothesis, two corroborating observations, one alternative cause, the responsible owner, and a recovery criterion. Do not invent attacker identities.

---

[Contents](README.md) · [Previous](15-ethics-and-law.md) · [Next](17-faq-glossary.md)
