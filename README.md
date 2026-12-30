# zerOm AI benchmarks

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25468469.svg)](https://doi.org/10.5281/zenodo.25468469)

Reproducible benchmark results and verification files for axon, Causal AI by zerOm AI.

This repository lets anyone independently verify our published numbers. It includes what is needed to recompute the scores: the protocol, the output files and the scoring scripts. axon's proprietary models and training code stay private.

## What is here

| Folder | What it holds |
|---|---|
| `commitments/` | Fingerprints of our frozen settings, published before a result is scored |
| `results/fev-bench/` | axon-retail-pro on the fev-bench leaderboard: 1st in Retail, as of 21 December 2026 |
| `results/freshretailnet-50k/` | axon on FreshRetailNet-50K: 21% lower recovery error, transfer to unseen stores, and the scoring files |
| `results/llm-reasoning-risk/` | axon and Claude Sonnet 5.6 on retail decisions with planted, known answers: how repeatable and usable the answers are, and the scoring files |

More results are added here, one folder per benchmark, as they are released.

## How to read a result

Each result answers two separate questions.

1. **Is the arithmetic right?** Run the scoring code on our output files. You should get our numbers.
2. **Was the result produced fairly?** We freeze our settings and write down what we will measure before we score anything. We publish a fingerprint of those files here first. After scoring, we publish the protocol and the rule that was fixed in advance. Where a full plan describes how axon works, it stays private, and it can be checked against its fingerprint.

Results scored before this repository was created followed the same internal pre-registration discipline, archived in our private repository. New evaluations publish a public fingerprint here beforehand. Where an evaluation's pre-registration was committed only in our private repository, its fingerprints, commit hashes and times are published with the result, in that result's own `commitments/` folder. Each result page says which applies.

Where a benchmark's own maintainers scored or reviewed an entry, the result page links directly to their record.

## Citing

Each release of this repository is archived at Zenodo. To cite all versions, use [10.5281/zenodo.25468469](https://doi.org/10.5281/zenodo.25468469). Each result page gives the DOI of the release that recorded it.

## Licence

The contents of this repository are released under [CC BY 4.0](LICENSE): reuse with credit to zerOm AI. © 2026 Zerom AI Technologies FZ L.L.C. Benchmark datasets and third-party code keep their own licences, named where they appear.

## Contact

zerOm AI · [zerom.ai](https://zerom.ai/) · admin@zerom.ai
