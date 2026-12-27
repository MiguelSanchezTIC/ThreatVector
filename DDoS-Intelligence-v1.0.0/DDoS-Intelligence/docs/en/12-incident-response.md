# Incident response and evidence

[Contents](README.md) · [Previous](11-host-and-home.md) · [Next](13-offline-lab.md)

[English](../en/12-incident-response.md) · [Deutsch](../de/12-incident-response.md) · [Tetun](../tet/12-incident-response.md)

## During an incident
1. Open a private incident ticket, assign a coordinator, and record first observed UTC time.
2. Confirm impact across users, locations and services. Collect provider status, link graphs, application errors and deployment changes.
3. Contact the ISP/host's emergency channel. Describe affected assets you administer and symptoms, not unsupported accusations.
4. Choose approved mitigations with the provider and relevant owners. Record each change, timestamp, outcome and rollback owner.
5. Update users via an independent status channel. Do not publish internal IPs, raw logs or alleged attacker identities.
6. Verify recovery with external checks, application metrics and user reports. Gradually remove temporary controls if safe.
7. Conduct a blameless review and track corrective actions.

## Evidence integrity
Retain original exports securely with UTC timezone, collection time, source, operator and incident ID. Preserve only relevant information under applicable policy. Compute hashes of original files and store them separately; maintain a chronological access and transfer record. Redact personal data, tokens, cookies and internal addresses from copies shared publicly. A hash can verify file integrity, not the truth of conclusions.

## Severity example
SEV-1: critical service unavailable to many users or safety/business-critical impact; activate incident leadership. SEV-2: major degradation with partial service; assign a coordinator and escalate. SEV-3: limited scope or suspicious anomaly without significant impact; monitor and investigate. Adapt definitions to your organization. See [templates](14-templates.md).

## Sources and further reading

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)

---

[Contents](README.md) · [Previous](11-host-and-home.md) · [Next](13-offline-lab.md)
