# Free PQC Readiness Assessment & Migration Plan

Prepared by Ashish Srivastava · Independent vCISO advisory
Source baseline reviewed: 5 December 2026

Protect information that must remain confidential for years, and identify the cryptographic dependencies that could slow your next technology refresh. Start with one important business service, a useful inventory and a migration plan your team can own.

## Decision for leadership

Which cryptographic dependencies should we investigate, replace or pilot first—and what can wait?

## Free scope

One business service · up to 20 declared cryptographic dependencies · evidence-led desktop review

No assessment fee and no obligation to purchase further work. Scope and scheduling are confirmed before kickoff. Proposed report target: 5–7 business days after the agreed inputs are complete. This is a scheduling target, not a guaranteed service-level commitment.

## You receive

### Cryptographic inventory

An editable register of up to 20 dependencies: purpose, algorithm or protocol, service and supplier owner, data lifetime, evidence, upgrade path and unknowns.

### Business risk ranking

A prioritized view separating long-lived confidentiality exposure from signature and identity dependencies, with confidence levels and consequences for the service.

### Migration roadmap

A proposed 30 / 60 / 90-day preparation sequence, followed by service-specific migration waves, supplier questions, pilot acceptance criteria and rollback needs.

### Leadership decision brief

A short report explaining what to fund next, what evidence is missing, who should own it and which decisions need engineering or supplier confirmation.

## Review coverage

### Data lifetime and exposure

Classify information by how long confidentiality matters, where it travels, who can capture it and how difficult systems are to change. “Harvest now, decrypt later” is a prioritization scenario, not a prediction of when a cryptographically relevant quantum computer will exist.

### Public-key dependencies

Trace RSA, Diffie–Hellman and elliptic-curve dependencies across TLS, VPNs, certificates, PKI, SSH, code signing and key wrapping. Record actual configurations where available; product names alone are insufficient evidence.

### Purpose before algorithm

Separate key establishment from digital signatures. NIST FIPS 203 specifies ML-KEM for key establishment; FIPS 204 and 205 specify ML-DSA and SLH-DSA for signatures. A new key exchange does not automatically replace a certificate signature.

### Symmetric cryptography and key custody

Record encryption-at-rest, key sizes, key-encryption relationships, HSMs, KMS, backup and recovery. Do not label every encrypted asset quantum-vulnerable: symmetric algorithms need a different analysis from RSA or ECC.

### Suppliers and cloud boundaries

Identify the customer-controlled layer, managed service, firmware, client library and external partner dependencies. Ask for supported protocol combinations and dated supplier evidence; regional availability and interoperability are verified before a pilot.

### Migration and operational safety

Identify cryptographic agility, algorithm negotiation, certificate size, latency, compatibility, fail-closed behavior, downgrade exposure, recovery and rollback tests. Use maintained implementations and approved change control.

## Inputs

- A redacted service and supplier architecture diagram, plus a nominated application or platform owner.
- Certificate / TLS / VPN / signing configuration summaries or an existing crypto inventory; no private keys.
- Information confidentiality lifetime, business impact, refresh windows and relevant client / appliance versions.

## Scope boundary

The free review uses supplied evidence; it is not an estate-wide cryptographic discovery scan, cryptanalysis, production migration, HSM implementation or certification of quantum safety. Unknown dependencies remain explicitly unknown.

## Proposed next 90 days (implementation is outside the free assessment)

### First 30 days

Confirm owners, complete evidence gaps and obtain supplier roadmaps for the highest-priority dependencies.

### Days 31–60

Design a bounded compatibility pilot with representative clients, operational measurements and rollback criteria.

### Days 61–90

Review pilot evidence, estimate migration options and approve the first service wave. Full migration dates depend on the estate and ecosystem.

## Evidence standard

Each finding records source, date, scope, owner and confidence. Status is evidenced, declared, confirmed gap, missing evidence, not applicable with rationale, or outside scope. A successful test is limited to the tested case and version. No client outcome is asserted in this service description.

## Start a conversation

https://cybersmeashish.github.io/assessments/pqc-readiness/#request

Only a non-confidential summary belongs in the public GitHub collaboration request. Agree a private channel and handling terms before providing evidence. Never post credentials, personal records or undisclosed vulnerabilities.

## Primary references

- [CISA / NSA / NIST: quantum readiness and cryptographic inventory](https://www.cisa.gov/resources-tools/resources/quantum-readiness-migration-post-quantum-cryptography)
- [NIST: first three finalized PQC standards](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards)
