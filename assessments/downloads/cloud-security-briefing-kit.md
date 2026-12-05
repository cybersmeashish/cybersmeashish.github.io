# Free Cloud Security Review

Prepared by Ashish Srivastava · Independent vCISO advisory
Source baseline reviewed: 5 December 2026

Start with one AWS account and one important workload. Understand who can reach your data, whether suspicious activity would be noticed, and whether your team is ready to contain an incident and recover.

## Decision for leadership

Which cloud weaknesses should we address first to protect customers, essential operations and recovery?

## Free scope

One AWS account · one workload · up to 10 redacted evidence exports · no standing account access required

No assessment fee and no obligation to purchase further work. Scope and scheduling are confirmed before kickoff. Proposed report target: 5–7 business days after the agreed inputs are complete. This is a scheduling target, not a guaranteed service-level commitment.

## You receive

### Leadership exposure brief

A concise view of the selected workload, critical data / service dependencies, top findings and decisions requiring business ownership.

### Evidence-backed findings

Prioritized observations linked to the supplied IAM, detection, protection and response evidence, with impact, confidence and unknowns.

### Remediation backlog

A practical first-action plan with accountable owners, AWS implementation options, dependencies, cost considerations and verification steps.

### Readiness scorecard

A scoped baseline that distinguishes evidenced controls, declared controls, confirmed gaps, missing evidence and checks outside the review.

## Review coverage

### Identity and permissions

Review federation / SSO, MFA, root-account handling, long-lived keys, privileged roles, role trust policies, service identities and external access. Evaluate resource policies, permission boundaries and organizational guardrails when relevant evidence is supplied.

### Detection and audit visibility

Review CloudTrail event coverage and protection, security alerts, routing, named responders and evidence of triage. Confirm management versus data events, Region coverage and operational ownership rather than counting enabled products.

### Data and secrets

Review data classification, public / cross-account exposure, encryption and key policies, secrets handling and access paths to sensitive stores. Separate configured encryption from evidence that unauthorized access is denied.

### Workload and network boundaries

Review internet exposure, security groups, private connectivity, egress assumptions and deployment authority around the chosen service. Trace a business data or action path to identify where a permission or network boundary matters.

### Incident readiness

Review a practical route from suspicious event to owner, containment decision, evidence preservation, communications and controlled recovery. Check whether emergency credentials and escalation contacts are available when normal identity services fail.

### Backup, restoration and operating discipline

Review backup separation, retention, restore evidence, destructive-access controls and change ownership. A successful backup job is different from a measured restoration of an essential service.

## Inputs

- One high-level workload diagram, business criticality, recovery expectations and a named AWS workload owner.
- Redacted IAM / resource-policy summaries and existing AWS Config, CloudTrail, Security Hub or GuardDuty exports, if already available.
- Incident runbook, backup / restoration summary and relevant account / Region coverage. Do not create paid resources merely to request a review.

## Scope boundary

The free review is a point-in-time evidence and configuration review. It excludes penetration testing, exploitation, continuous monitoring, emergency response, production changes and an organization-wide audit. Findings are bounded by the supplied artifacts; no “secure” certification or breach-prevention guarantee is issued.

## Proposed next 90 days (implementation is outside the free assessment)

### First 30 days

Validate priority findings, assign owners and plan the least-disruptive access, visibility and data-protection fixes.

### Days 31–60

Implement approved changes and verify representative allowed / denied actions and alert routes.

### Days 61–90

Exercise containment and restoration, review exceptions and decide whether to extend the baseline to further accounts.

## Evidence standard

Each finding records source, date, scope, owner and confidence. Status is evidenced, declared, confirmed gap, missing evidence, not applicable with rationale, or outside scope. A successful test is limited to the tested case and version. No client outcome is asserted in this service description.

## Start a conversation

https://cybersmeashish.github.io/assessments/cloud-security/#request

Only a non-confidential summary belongs in the public GitHub collaboration request. Agree a private channel and handling terms before providing evidence. Never post credentials, personal records or undisclosed vulnerabilities.

## Primary references

- [AWS Well-Architected Framework: Security](https://docs.aws.amazon.com/wellarchitected/latest/framework/security.html)
- [AWS IAM: security best practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)
- [AWS CloudTrail: management and data events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-management-events-with-cloudtrail.html)
