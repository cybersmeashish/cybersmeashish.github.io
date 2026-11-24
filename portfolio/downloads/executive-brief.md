# Executive decision brief
## Bounded AWS, SaaS and AI access review
Prepared for an enterprise sponsor by Ashish Srivastava, vCISO & Cybersecurity Consultant.
**Synthetic reference decision. No client engagement, production finding or commercial quote is claimed.**

## Decision requested
Authorize a bounded review of one AWS account or agreed landing-zone slice, up to three SaaS integrations and one AI workflow. Assign a sponsor and control owners. Agree the evidence needed before the selected AI workflow handles sensitive data or executes high-impact actions.

## Why this decision matters
The reference inventory records broad customer-data permissions, long-lived non-human credentials, an AI approval gap and dormant active access. It also lacks revocation and activity evidence for three identities. These are conditions to investigate; this exercise does not demonstrate a production attack or quantify financial loss.

## Options
1. **Continue on existing assertions.** Least immediate project effort; leaves unknown effective access and evidence gaps. Document who accepts the unresolved risk and until when.
2. **Authorize a bounded review and gate selected high-impact AI actions. Recommended reference option.** Establish evidence, owners and a prioritized plan before committing to wider remediation. Restrict the action in scope until its acceptance tests are satisfied.
3. **Begin an enterprise-wide redesign.** May be appropriate for systemic issues, but requires discovery across more accounts, suppliers and business processes. Approve after the bounded review clarifies dependencies unless an existing incident demands immediate action.

## Proposed scope and outputs
Scope: one AWS account/landing-zone slice, up to three SaaS integrations, one AI workflow and three priority access paths. Proposed review duration: ten working days after evidence is ready, subject to agreed complexity and access.

Outputs: identity-to-data map; evidence-backed findings and open questions; accountable owners; sequenced remediation; acceptance gates; executive readout and handover. Cloud and SaaS changes are authorized separately.

## Costs and assumptions
There is no quoted price. For planning only, assume 8-12 consultant days plus 3-5 combined client-team days for evidence collection and review. Validate these assumptions during discovery. Consultant fee = agreed day rate x agreed billable days, or a fixed fee for equivalent scope. Separately price implementation, platform/license costs, travel and taxes where applicable. Client effort, evidence quality, account complexity and integration support affect the estimate. This is not a market benchmark.

## Results available now
The offline analyzer records 10 failed checks and six evidence gaps in synthetic baseline metadata; the proposed fixture records zero failed or unresolved checks. Twenty-one regression tests passed. This supports the review method and analyzer behavior, not a production security conclusion.

## Acceptance gates for implementation
- Owners confirm legitimate access and effective permissions for the selected paths.
- High-impact agent actions require externally enforced approval and cannot bypass it.
- Allowed datasets are enforced; unauthorized access fails in agreed tests.
- Relevant activity is attributable; issued and downstream access can be revoked within the agreed window.
- The operational owner accepts runbooks, evidence and remaining exceptions.

## Residual risk and next review
The reference leaves live effective access, approval enforcement, prompt injection, tenant isolation, sovereignty and supplier dependencies unverified. Record remaining risk with an owner, rationale and expiry. Reassess when integrations, identity privileges, datasets, AI tools or operating boundaries change.

## Sponsor and owner responsibilities
Sponsor: approve scope, priorities and risk decisions. Platform/IAM owner: AWS evidence and permissions. SaaS owner: integrations and tokens. AI owner: action and data boundaries. Security owner: observation and response evidence. Agree a private channel and evidence handling before sharing customer material.
