# zerOm benchmarks

Public evidence for the benchmark results of axon, Causal AI by zerOm.

This repository lets anyone check our published numbers. It holds what a check needs: the protocol we followed, the files we scored, and the scoring code. It does not hold axon's models or code.

## What is here

| Folder | What it holds |
|---|---|
| `commitments/` | Fingerprints of our frozen settings, published before a result is scored |

Results will be added here, one folder per benchmark, as they are released.

## How to read a result

Each result answers two separate questions.

1. **Is the arithmetic right?** Run the scoring code on our output files. You should get our numbers.
2. **Was the result produced fairly?** We freeze our settings and write down what we will measure before we score anything. We publish a fingerprint of those files here first. After scoring, we publish the files themselves, and anyone can confirm they match.

Results scored before this repository existed followed the same protocol: the settings were frozen and the plan was written down before scoring. At that time the record was kept in our private repository; from now on its fingerprint is made public here first. We publish the plan with each result, and the result's page notes which of the two applies. Where the benchmark's own maintainers scored or reviewed the result, the page links to their record.

## Contact

[zerom.ai](https://zerom.ai/) · admin@zerom.ai
