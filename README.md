# Agency Onboarding Verifier Lite

[Try the free onboarding lab](https://synccraftai.xyz/agency-onboarding-lab/)

Compare the asset types your team expected with a read-back snapshot collected ten minutes after onboarding. This offline Python CLI reads JSON and reports missing types. It cannot confirm payment, check memberships or contact providers.

Run `python -B check.py example.json`. The sample reports a missing folder and exits 1. A complete snapshot exits 0 and invalid input exits 2. Run `python -B -m unittest -v` to test. Use type labels only. Keep client records out of Git.

| Capability | Lite | Pro Kit |
| --- | --- | --- |
| Snapshot comparison | Yes | Yes |
| Persistent payment-gated orchestration | — | Yes |
| Adapter interface and n8n template | — | Yes |

[Ask about the Pro Kit](mailto:hello@synccraftai.xyz?subject=Onboarding-Verifier) · MIT · SyncCraftAI