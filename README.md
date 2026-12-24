# Mamanth Kondapalli | Forward Deployed Engineering Portfolio

I build customer-facing RAG applications, tool-using agents, enterprise integrations, and reliable production machine learning systems. [Explore the live portfolio](https://mamanthkondapalli.github.io/).

## Try the demos

| Demo | What to look for |
| --- | --- |
| [RAG Release Lab](https://mamanthkondapalli.github.io/#release-lab) | Switch retrieval scenarios to see how recall can stay high while the demo cites the wrong source. [Reproduce the checks in GitHub Actions](https://github.com/Mamanthkondapalli/rag-release-gate/actions/runs/50638602612). |
| [Document Chatbot](https://mamanthkondapalli.github.io/#project-rag) | Inspect ranked sources and see when the retrieval demo declines to cite unsupported evidence. |
| [Skin Analysis App](https://mamanthkondapalli.github.io/#project-skin) | Inspect an illustrative capture quality gate backed by documented TypeScript thresholds; no camera or medical analysis is performed. |
| [Healthcare Risk](https://mamanthkondapalli.github.io/#project-health) | Move the classification threshold to see the precision–recall trade-off and read the holdout-isolation evidence. |
| [Inventory Forecasting](https://mamanthkondapalli.github.io/#project-inventory) | Try the reorder simulator and compare Prophet with a seasonal-naive baseline on rolling holdouts. |

These are independent projects. The browser demos use sample or synthetic data and don't report production results.

## Run locally

Serve this repository from its root with `python3 -m http.server 8000`, then open `http://localhost:8000`. The site is static and has no build step.
