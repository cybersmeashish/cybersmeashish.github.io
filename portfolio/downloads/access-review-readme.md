# Access Evidence Review

A dependency-free, offline review of normalized identity metadata. Author: Ashish Srivastava.

## Reproduce

Requires Python 3.10+; no cloud account, packages or credentials are required.

```sh
python access_review.py examples/baseline.json --format markdown
python access_review.py examples/proposed.json --format markdown
python -m unittest discover -s tests -v
```

Use `--output report.json` to save JSON; `--dormant-days 60` to change the review threshold; `--fail-on-findings` to return 1 for failed or unresolved checks. Invalid input returns 2. Without the flag, exit 0 means the review ran, not that the environment is secure.

## What the tool does

Evaluates nine reference control families against an analyst-supplied inventory. Emits an identity, rule, severity, evidence fields, reason, status and suggested next step for each check. Null or missing evidence becomes `needs_review`, not a passing result. The scope and input checksum accompany every report.

## What the demonstration proves

The supplied fixtures are synthetic. The proposed fixture describes intended metadata after design changes; it is not a deployed AWS configuration. The references beginning `synthetic:` are labels, not authenticated production evidence. Tests verify analyzer behavior, including malformed data and unknown evidence. Passing assertions can still be false: a human reviewer must inspect the source evidence and validate the actual environment.

## Input contract

Top level: `schema_version` = `1.0`, non-empty `scope`, non-empty `identities` array. Each identity requires unique `id` and `kind`: `human`, `workload`, `saas_integration` or `ai_agent`.

Optional fields: booleans `active`, `privileged`, `phishing_resistant_mfa`, `customer_data_access`, `approval_required`; text `owner`, `activity_evidence_ref`; `credential_type` (`temporary`, `long_lived`); `permission_scope` (`scoped`, `broad`); nonnegative integer `last_used_days_ago`; `impact` (`read_only`, `high`); list of strings `allowed_datasets`; `revocation_test` object with `status` (`passed`, `failed`, `not_tested`) and optional `evidence_ref`. Null/missing values represent unknown evidence. Empty owner text means observed absence; missing owner means unknown. Metadata is supplied manually: there are no collection adapters.

## Interpretation and limitations

- Inactive identities are excluded from active-access checks. Verify actual revocation before setting this field; the analyzer trusts supplied metadata.
- The 90-day inactivity threshold is a chosen reference parameter, not an AWS requirement.
- A `scoped` label is not effective-policy analysis. Inspect identity policies, resource policies, trusts, permission boundaries and organizational controls separately.
- A reference to activity logs does not establish data-event coverage or retention. Test the specific action and dataset.
- A recorded approval requirement does not prove enforcement. Test the external gate, replay and bypass cases.
- Sovereignty, tenancy, encryption, prompt injection, supplier dependencies and recovery require additional review.
- No network calls, live credentials, active exploitation or environment changes.

## Reuse

MIT licensed; retain attribution. Extend it through a reviewed collector or additional controls, with tests and explicit limitations. Contributions should include a synthetic failing example, expected result and scope. Never attach customer data or secrets.
