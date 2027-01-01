# Mamanth Kondapalli | Forward Deployed Engineering Portfolio

I build customer-facing RAG applications, tool-using agents, enterprise integrations, and reliable production machine learning systems. [Explore the live portfolio](https://mamanthkondapalli.github.io/).

## Try the demos

| Demo | What to look for |
| --- | --- |
| [RAG Release Lab](https://mamanthkondapalli.github.io/#release-lab) | Compare ranking, unsupported citations and an exported-ID access violation. The policy blocks release even with perfect quality scores. [Reproduce the policy fixture](https://github.com/Mamanthkondapalli/rag-release-gate/blob/b2ee85b7d72abfb1625b683c195d757540b88f09/README.md#optional-document-access-policy-synthetic-example). |
| [Document Chatbot](https://mamanthkondapalli.github.io/#project-rag) | Replay 16 actual synthetic support-tool CLI scenarios, including approval, revision, receipt reconciliation and bounded read-only retries. Selected [content-free action trace receipts](https://github.com/Mamanthkondapalli/rag-document-chatbot/blob/bd6fc16068a69113c4a2cdca319f047f41b671fe/README.md#opt-in-support-action-diagnostics) distinguish action attempts from attachments. [Passing CI](https://github.com/Mamanthkondapalli/rag-document-chatbot/actions/runs/53155103788). |
| [Skin Analysis App](https://mamanthkondapalli.github.io/#project-skin) | Explore an illustrative quality gate, foreground-only recovery and [keyboard focus regression checks](https://github.com/Mamanthkondapalli/skin-analysis-app/blob/5a09a934c23b326309be9a276bf6827105d6301c/README.md#keyboard-navigation-and-route-focus). [61-test and synthetic browser CI](https://github.com/Mamanthkondapalli/skin-analysis-app/actions/runs/53185813321); native accessibility, hardware cancellation and medical accuracy not validated. |
| [Healthcare Risk](https://mamanthkondapalli.github.io/#project-health) | Explore threshold trade-offs, manifest/worker checks, [synthetic feature drift](https://github.com/Mamanthkondapalli/healthcare-risk-platform/blob/b95b576a14f970490394eeae1b628785ff53e0ee/README.md#offline-synthetic-feature-drift-diagnostics) and [paired model-release evaluation](https://github.com/Mamanthkondapalli/healthcare-risk-platform/blob/35bd710c978122a8f0d53edd7360086c2d54c478/README.md#offline-synthetic-model-release-gate). A weak diabetes challenger blocks despite improved recall and unchanged heart model; invalid bundles return no scores. [182-test CI](https://github.com/Mamanthkondapalli/healthcare-risk-platform/actions/runs/53006118723). |
| [Inventory Forecasting](https://mamanthkondapalli.github.io/#project-inventory) | Try the reorder simulator, clean/stale/future preflight and [transactional batch publication](https://github.com/Mamanthkondapalli/inventory-forecasting-optimization/blob/e6aaaaf344a12b70775963f7a6ade980cdb09d58/README.md#atomic-forecast-batch-publication): late SQL rollback preserves the prior batch; post-commit JSON export failure permits repair without fitting. [55-test and benchmark CI](https://github.com/Mamanthkondapalli/inventory-forecasting-optimization/actions/runs/53171022808). |

These are independent projects. The browser demos use sample or synthetic data and don't report production results.

## Run locally

Serve this repository from its root with `python3 -m http.server 8000`, then open `http://localhost:8000`. The site is static and has no build step.
