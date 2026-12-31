# Mamanth Kondapalli | Forward Deployed Engineering Portfolio

I build customer-facing RAG applications, tool-using agents, enterprise integrations, and reliable production machine learning systems. [Explore the live portfolio](https://mamanthkondapalli.github.io/).

## Try the demos

| Demo | What to look for |
| --- | --- |
| [RAG Release Lab](https://mamanthkondapalli.github.io/#release-lab) | Compare ranking, unsupported citations and an exported-ID access violation. The policy blocks release even with perfect quality scores. [Reproduce the policy fixture](https://github.com/Mamanthkondapalli/rag-release-gate/blob/b2ee85b7d72abfb1625b683c195d757540b88f09/README.md#optional-document-access-policy-synthetic-example). |
| [Document Chatbot](https://mamanthkondapalli.github.io/#project-rag) | Replay 16 actual synthetic support-tool CLI scenarios, including approval, revision, receipt reconciliation and [bounded read-only retries](https://github.com/Mamanthkondapalli/rag-document-chatbot/blob/48197325df3a211f00eb288fb92f7f9920a1e15e/README.md#bounded-read-only-retry-budget). Compare recovered, exhausted, terminal, stale and generation failure outcomes. [Passing CI](https://github.com/Mamanthkondapalli/rag-document-chatbot/actions/runs/52980667108). |
| [Skin Analysis App](https://mamanthkondapalli.github.io/#project-skin) | Explore an illustrative quality gate and [foreground-only scan recovery](https://github.com/Mamanthkondapalli/skin-analysis-app/blob/326ae6ca36b821ebf6344fef184fe44fec71a260/README.md#foreground-only-camera-scan-lifecycle). Simulated hidden events interrupt held JPEG responses without stale results or automatic restart; retry waits for the old SDK promise. [61-test and synthetic browser CI](https://github.com/Mamanthkondapalli/skin-analysis-app/actions/runs/53027543496); no hardware cancellation or medical validation. |
| [Healthcare Risk](https://mamanthkondapalli.github.io/#project-health) | Explore threshold trade-offs, manifest/worker checks, [synthetic feature drift](https://github.com/Mamanthkondapalli/healthcare-risk-platform/blob/b95b576a14f970490394eeae1b628785ff53e0ee/README.md#offline-synthetic-feature-drift-diagnostics) and [paired model-release evaluation](https://github.com/Mamanthkondapalli/healthcare-risk-platform/blob/35bd710c978122a8f0d53edd7360086c2d54c478/README.md#offline-synthetic-model-release-gate). A weak diabetes challenger blocks despite improved recall and unchanged heart model; invalid bundles return no scores. [182-test CI](https://github.com/Mamanthkondapalli/healthcare-risk-platform/actions/runs/53006118723). |
| [Inventory Forecasting](https://mamanthkondapalli.github.io/#project-inventory) | Try the reorder simulator and compare Prophet with a seasonal-naive baseline on rolling holdouts. Replay clean, stale and future-dated preflight fixtures, with [reproducible JSON reports in CI](https://github.com/Mamanthkondapalli/inventory-forecasting-optimization/actions/runs/51975203887). |

These are independent projects. The browser demos use sample or synthetic data and don't report production results.

## Run locally

Serve this repository from its root with `python3 -m http.server 8000`, then open `http://localhost:8000`. The site is static and has no build step.
