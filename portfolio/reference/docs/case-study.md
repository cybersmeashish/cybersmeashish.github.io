# Case study: reviewing enterprise access across AWS, SaaS and an AI workflow
**Evidence category: synthetic reference demonstration. No customer deployment or client result is claimed.**

## Business question
Which declared access conditions and evidence gaps should an enterprise team resolve before relying on a connected AI workflow with customer-data access?

## Scope and assumptions
The reference inventory models one AWS account, GitHub, a collaboration SaaS and CRM, plus one support AI assistant. Four representative identities are reviewed: platform administrator, CRM export connector, support AI agent and retired build connector. No real AWS resource, customer record, credential or SaaS tenant was inspected. The SaaS products are context for the model, not connected collectors.

## My contribution in this portfolio reference
Developed the normalized inventory contract, nine control families, offline analyzer, synthetic baseline and proposed fixtures, regression tests, reports and decision materials. The review separates declared failures from missing evidence and makes the next validation step explicit. It does not claim that exploitability or production controls were tested.

## Starting conditions
1. The administrator is declared privileged, lacks the selected phishing-resistant authentication control and has broad customer-data permissions.
2. A CRM connector has no assigned owner, uses a long-lived credential and has broad customer-data permissions.
3. The AI agent has a long-lived credential, broad customer-data permissions, wildcard dataset access and no declared approval for high-impact actions.
4. A build connector remains active despite 120 days of declared inactivity. The reference threshold is 90 days, chosen for this exercise.
5. Three identities lack revocation-test evidence and attributable activity references.

The baseline yields **10 failed metadata checks, six checks needing evidence, eight passing checks and 12 not-applicable checks**. Several checks relate to the same access path; the counts are not ten independently demonstrated attacks.

## Proposed design changes
- Require the selected privileged-human authentication control and scope declared customer-data permissions.
- Assign the CRM integration owner and replace declared long-lived non-human credentials with temporary credentials.
- Limit the AI agent to an approved support dataset and require approval for high-impact actions.
- Record the retired build connector as inactive after dependency review.
- Add synthetic references for revocation and activity contracts.

The proposed inventory is a second fixture, not applied infrastructure. Some SaaS products may require long-lived secrets: in a real review, record a justified exception, ownership, rotation and compensating controls instead of assuming federation is available.

## Verified result and reproduction
The analyzer was executed on both fixture files. The proposed metadata yields **zero failed checks, zero checks needing review, 19 passing checks and 17 not-applicable checks**. The lower number of applicable checks reflects retirement of one identity. **21 regression tests passed**, including unknown evidence, approval boundaries, invalid input and CLI failure behavior.

```sh
cd tool
python access_review.py examples/baseline.json --format markdown
python access_review.py examples/proposed.json --format markdown
python -m unittest discover -s tests -v
```

Inspect the generated reports and input SHA-256 checksums. `synthetic:` references are illustrative labels and are not validated evidence.

## Production acceptance gates
An enterprise implementation would require separately observed evidence:
- Effective AWS permissions, trusts, resource policies and organizational controls constrain the specific access path.
- SaaS scopes, consent, ownership and token lifecycle match the agreed task.
- Unauthorized dataset and high-impact AI actions are blocked by enforcement outside the model; approvals cannot be bypassed or replayed.
- Revocation removes already-issued and downstream access within the agreed window.
- Selected activity is attributable, recorded and retained with the required data-event coverage.
- Owners accept operational procedures and any time-limited exceptions.

## Residual risk and boundaries
The analyzer trusts supplied metadata. It does not collect cloud data, authenticate evidence, evaluate effective AWS policies, test prompt injection or tenant isolation, validate sovereignty, calculate breach probability, or establish compliance. Zero declared failures does not establish security or production readiness.

## Collaboration record from this reference
The supporting method includes a scope contract, evidence register, decision log, owner-based actions and acceptance gates. These show the proposed working method; no client reference or teamwork endorsement is claimed. A future authorized client case should record actual dates, role, measured baseline and result, reviewers, publication permission and attribution.
