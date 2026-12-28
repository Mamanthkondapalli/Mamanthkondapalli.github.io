# Mamanth Kondapalli | Forward Deployed Engineering Portfolio

I build customer-facing RAG applications, tool-using agents, enterprise integrations, and reliable production machine learning systems. [Explore the live portfolio](https://mamanthkondapalli.github.io/).

## Try the demos

| Demo | What to look for |
| --- | --- |
| [RAG Release Lab](https://mamanthkondapalli.github.io/#release-lab) | Compare ranking, unsupported citations and an exported-ID access violation. The policy blocks release even with perfect quality scores. [Reproduce the policy fixture](https://github.com/Mamanthkondapalli/rag-release-gate/blob/b2ee85b7d72abfb1625b683c195d757540b88f09/README.md#optional-document-access-policy-synthetic-example). |
| [Document Chatbot](https://mamanthkondapalli.github.io/#project-rag) | Inspect ranked sources and replay seven actual synthetic support-tool CLI scenarios (approval, scope, schema, retry and local SQLite lost-acknowledgement recovery). [Run the offline chatbot-to-gate export](https://github.com/Mamanthkondapalli/rag-document-chatbot/blob/98cb62d8fb607c3863ee0ef5a1be6e3965367868/README.md#export-real-query-results-to-the-rag-release-gate-offline), [content-free query diagnostics](https://github.com/Mamanthkondapalli/rag-document-chatbot/blob/b5790fd9c6eff380ea4a845abe643aa07187d4eb/README.md#opt-in-query-diagnostics-content-free-jsonl), the [scoped support-tool demo](https://github.com/Mamanthkondapalli/rag-document-chatbot/blob/18e4d3938c6fa408a004676e08ae9db8b0d6214c/README.md#scoped-support-tool-demo-offline) and [durable retry](https://github.com/Mamanthkondapalli/rag-document-chatbot/blob/10f1222afe47ed20decfea6736d731d9e67681bd/README.md#local-durable-mock-and-lost-acknowledgement) ([passing CI](https://github.com/Mamanthkondapalli/rag-document-chatbot/actions/runs/52316014446)). |
| [Skin Analysis App](https://mamanthkondapalli.github.io/#project-skin) | Inspect an illustrative capture quality gate and [61-test scan, navigation, readiness/recovery and desktop/narrow browser CI evidence](https://github.com/Mamanthkondapalli/skin-analysis-app/actions/runs/52364509255); no camera or medical analysis is performed. [Run the local synthetic browser demo](https://github.com/Mamanthkondapalli/skin-analysis-app/blob/94acefcfdfa3143aedf1e1188aaae59eb6956691/README.md#browser-demo-local-no-account-or-camera) and [preview recovery](https://github.com/Mamanthkondapalli/skin-analysis-app/blob/ac7bb1090c565f16ea645b9299120d53901bf7e9/README.md#camera-preview-readiness-and-recovery). |
| [Healthcare Risk](https://mamanthkondapalli.github.io/#project-health) | Move the classification threshold to see the precision–recall trade-off and replay strict release verification versus structural readiness and an already-running worker. [Reproduce the release checks](https://github.com/Mamanthkondapalli/healthcare-risk-platform/blob/1a389a88e5b9f83a7a78c73bcde3211e9b78d41e/README.md#model-release-identity-and-compatibility) ([126-test CI](https://github.com/Mamanthkondapalli/healthcare-risk-platform/actions/runs/52342891522)). |
| [Inventory Forecasting](https://mamanthkondapalli.github.io/#project-inventory) | Try the reorder simulator and compare Prophet with a seasonal-naive baseline on rolling holdouts. Replay clean, stale and future-dated preflight fixtures, with [reproducible JSON reports in CI](https://github.com/Mamanthkondapalli/inventory-forecasting-optimization/actions/runs/51975203887). |

These are independent projects. The browser demos use sample or synthetic data and don't report production results.

## Run locally

Serve this repository from its root with `python3 -m http.server 8000`, then open `http://localhost:8000`. The site is static and has no build step.
