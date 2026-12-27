# Incident templates and checklists

[Contents](README.md) · [Previous](13-offline-lab.md) · [Next](15-ethics-and-law.md)

[English](../en/14-templates.md) · [Deutsch](../de/14-templates.md) · [Tetun](../tet/14-templates.md)

## Incident record
Copy to a private incident system.
| Field | Value |
|---|---|
| Incident ID / severity | [ID / SEV] |
| First observation (UTC) | [time] |
| Affected owned service | [service / asset ID] |
| Customer impact | [symptoms / scope] |
| Evidence | [private links / hashes] |
| Suspected cause and confidence | [hypothesis / unknown] |
| Coordinator / provider ticket | [contact / ID] |
| Changes / rollback | [time / decision / owner] |
| Recovery confirmation | [checks / time] |
| Follow-up | [action / owner / due date] |

## Provider support message
**Subject:** Suspected availability incident — request upstream investigation

Hello, we administer [service / account ID]. Since [UTC time] legitimate users have experienced [symptoms]. Our observations: [throughput, loss, errors, scope]. Please confirm whether your network observes congestion or mitigation events, advise on available protection and provide a ticket reference. We can share redacted evidence through your secure support channel. Thank you.

## Public status update
We are investigating degraded availability affecting [public service]. We are working with our infrastructure provider. We have not yet confirmed the cause. Next update: [time / timezone].

## Recovery checklist
- [ ] Independent availability checks pass.
- [ ] Throughput, losses, latency and errors return to expected ranges.
- [ ] Users confirm service functionality; monitor recurrence.
- [ ] Temporary changes reviewed; rollback completed or accepted.
- [ ] Evidence retained privately and corrective actions assigned.
- [ ] Publish a factual, non-attributive incident summary if appropriate.

---

[Contents](README.md) · [Previous](13-offline-lab.md) · [Next](15-ethics-and-law.md)
