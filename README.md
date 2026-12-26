# Mamanth Kondapalli | Forward Deployed Engineering Portfolio

I build customer-facing RAG applications, tool-using agents, enterprise integrations, and reliable production machine learning systems. [Explore the live portfolio](https://mamanthkondapalli.github.io/).

## Try the demos

| Demo | What to look for |
| --- | --- |
| [RAG Release Lab](https://mamanthkondapalli.github.io/#release-lab) | Compare ranking, unsupported citations and an exported-ID access violation. The policy blocks release even with perfect quality scores. [Reproduce the policy fixture](https://github.com/Mamanthkondapalli/rag-release-gate/blob/b2ee85b7d72abfb1625b683c195d757540b88f09/README.md#optional-document-access-policy-synthetic-example). |
| [Document Chatbot](https://mamanthkondapalli.github.io/#project-rag) | Inspect ranked sources and see when the retrieval demo declines to cite unsupported evidence. [Run the offline chatbot-to-gate export](https://github.com/Mamanthkondapalli/rag-document-chatbot/blob/98cb62d8fb607c3863ee0ef5a1be6e3965367868/README.md#export-real-query-results-to-the-rag-release-gate-offline) and [content-free query diagnostics](https://github.com/Mamanthkondapalli/rag-document-chatbot/blob/b5790fd9c6eff380ea4a845abe643aa07187d4eb/README.md#opt-in-query-diagnostics-content-free-jsonl). |
| [Skin Analysis App](https://mamanthkondapalli.github.io/#project-skin) | Inspect an illustrative capture quality gate and [61-test scan/recovery and navigation CI evidence](https://github.com/Mamanthkondapalli/skin-analysis-app/actions/runs/51995217615); no camera or medical analysis is performed. |
| [Healthcare Risk](https://mamanthkondapalli.github.io/#project-health) | Move the classification threshold to see the precision–recall trade-off and read the holdout-isolation evidence. |
| [Inventory Forecasting](https://mamanthkondapalli.github.io/#project-inventory) | Try the reorder simulator and compare Prophet with a seasonal-naive baseline on rolling holdouts. Replay clean, stale and future-dated preflight fixtures, with [reproducible JSON reports in CI](https://github.com/Mamanthkondapalli/inventory-forecasting-optimization/actions/runs/51975203887). |

These are independent projects. The browser demos use sample or synthetic data and don't report production results.

## Run locally

Serve this repository from its root with `python3 -m http.server 8000`, then open `http://localhost:8000`. The site is static and has no build step.
