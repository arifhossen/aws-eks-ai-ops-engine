# Architecture and trust boundaries

```text
Existing EKS / GitOps platform
  Kubernetes events/status | Argo CD/Rollouts | Prometheus | Loki
                    |
             read-only adapters (planned)
                    |
             FastAPI AI Ops Engine
                    |
          evidence validation/redaction
                    |
             Amazon Bedrock Converse
                    |
        structured advisory assessment
                    |
        persistence + dashboard API (planned)
                    |
             engineer / human review
```

## Authority model

| Concern | Authority |
|---|---|
| Workload state | Kubernetes |
| Alert detection | Prometheus / Alertmanager |
| Git desired state | Git repository |
| Reconciliation | Argo CD |
| Canary analysis and promotion/abort | Argo Rollouts + deterministic metrics |
| Explanation and recommendations | AI Ops Engine + Amazon Bedrock |
| Approval of GitOps change | Human reviewer |

The engine must not receive Kubernetes write permissions for the initial design. A dedicated read-only service account and separate IAM role are required when cluster collection is implemented.
