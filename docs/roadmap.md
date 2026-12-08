# Implementation roadmap

1. Foundation: API, configuration, Bedrock adapter, tests. (This initial repository)
2. Evidence adapters: Kubernetes read-only client, Prometheus query API, Loki query API, Argo CD/Rollouts read APIs.
3. Persistence: DynamoDB repository, TTL/retention policy, audit events.
4. GitHub integration: signed webhook validation, replay/idempotency protection, GitHub App least-privilege permissions, PR creation only after explicit workflow policy.
5. Dashboard: independent UI and authenticated read APIs for assessments, incidents, deployments, notifications and audit events.
6. Security hardening: authentication/authorization, request limits, secret redaction tests, prompt injection tests, structured output validation, audit controls.
7. Deployment: dedicated namespace, service account and least-privilege workload identity; private networking and observability.
8. Demonstrations: controlled OOMKilled diagnosis, successful progressive delivery report, deterministic failed-canary abort explanation.

Each phase requires review against the actual target environment. No Terraform apply or cluster mutation is part of this repository bootstrap.
