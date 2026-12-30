# Commitments

A commitment is a fingerprint of a file, published before we score a result. It shows that the file existed, in exactly that form, before the result was known.

## What we commit

For each scored evaluation, two files:

- **The pre-registration.** It names the benchmark, the data used for fitting and for selection, the data held out, the metric, and what will count as success.
- **The frozen settings.** The exact configuration that produces the result.

## How it works

1. We compute the SHA-256 fingerprint of each file.
2. We add one line per file to a commitment record in this folder and push it.
3. Right after the push, we ask the Internet Archive to capture the record. The capture's time is the date of the commitment. It is set by the archive, not by us.
4. We run the evaluation, once.
5. We publish the pre-registration with the result. The settings file stays private where it would describe the method; its fingerprint still shows that it did not change.

## The record

One file per evaluation, named `YYYY-MM-DD-<benchmark>-<short-name>.txt`:

```
benchmark: <name>
evaluation: <short name>
committed: <date, UTC>
sha256  <64 hex characters>  pre-registration
sha256  <64 hex characters>  settings
```

## How to verify one

Download the published pre-registration and run:

```
shasum -a 256 <file>
```

The output must equal the line in the record. Then open the record's capture at the Internet Archive, listed below, and confirm that its time is before the result was published.

## Captures

| Record | Captured (UTC) | Capture |
|---|---|---|
| `2026-12-20-frn50k-pipeline-seeds.txt` | 2026-12-20 12:25 | [archive](https://web.archive.org/web/20261220122504/https://raw.githubusercontent.com/saurabh-zerom/zerom-ai-benchmarks/c89f5b7ac03fa9f6602a4e8c09f0495b75ae7338/commitments/2026-12-20-frn50k-pipeline-seeds.txt) |
| `2026-12-20-frn50k-unseen-stores.txt` | 2026-12-20 12:25 | [archive](https://web.archive.org/web/20261220122547/https://raw.githubusercontent.com/saurabh-zerom/zerom-ai-benchmarks/c89f5b7ac03fa9f6602a4e8c09f0495b75ae7338/commitments/2026-12-20-frn50k-unseen-stores.txt) |
| `2026-12-20-frn50k-little-data.txt` | 2026-12-20 12:26 | [archive](https://web.archive.org/web/20261220122632/https://raw.githubusercontent.com/saurabh-zerom/zerom-ai-benchmarks/c89f5b7ac03fa9f6602a4e8c09f0495b75ae7338/commitments/2026-12-20-frn50k-little-data.txt) |
| `2026-12-20-frn50k-fixed-representation.txt` | 2026-12-20 12:26 | [archive](https://web.archive.org/web/20261220122652/https://raw.githubusercontent.com/saurabh-zerom/zerom-ai-benchmarks/c89f5b7ac03fa9f6602a4e8c09f0495b75ae7338/commitments/2026-12-20-frn50k-fixed-representation.txt) |
| `2026-12-21-frn50k-unseen-stores-paper-hours.txt` | 2026-12-22 10:02 | [archive](https://web.archive.org/web/20261222100251/https://raw.githubusercontent.com/saurabh-zerom/zerom-ai-benchmarks/8e3bef0a2b0cbc9f9795b39973bc5d19d793a5fc/commitments/2026-12-21-frn50k-unseen-stores-paper-hours.txt) |
| `2026-12-21-frn50k-lightgbm-feeds.txt` | 2026-12-22 10:03 | [archive](https://web.archive.org/web/20261222100304/https://raw.githubusercontent.com/saurabh-zerom/zerom-ai-benchmarks/cf963559fdecbc4ccbeae883cf7b1f19ddc015b7/commitments/2026-12-21-frn50k-lightgbm-feeds.txt) |
| `2026-12-22-frn50k-lightgbm-bias-corrected.txt` | 2026-12-22 10:03 | [archive](https://web.archive.org/web/20261222100320/https://raw.githubusercontent.com/saurabh-zerom/zerom-ai-benchmarks/32e21a740a7da027f6dc8a51ab2f9a6264c89db6/commitments/2026-12-22-frn50k-lightgbm-bias-corrected.txt) |
| `2026-12-22-frn50k-blind-forecaster-feeds.txt` | 2026-12-22 10:03 | [archive](https://web.archive.org/web/20261222100334/https://raw.githubusercontent.com/saurabh-zerom/zerom-ai-benchmarks/f2a6913bb315358ab34578edda71eb5901237a05/commitments/2026-12-22-frn50k-blind-forecaster-feeds.txt) |
| `2026-12-30-llm-reasoning-risk-gemini-arm.txt` | 2026-12-30 07:57 | [archive](https://web.archive.org/web/20261230075724/https://raw.githubusercontent.com/saurabh-zerom/zerom-ai-benchmarks/e2a71e47ba6ad80db2b2b3142c4fdacab4422800/commitments/2026-12-30-llm-reasoning-risk-gemini-arm.txt) |
| `2026-12-30-llm-reasoning-risk-gemini-arm-cap.txt` | 2026-12-30 14:19 | [archive](https://web.archive.org/web/20261230141939/https://raw.githubusercontent.com/saurabh-zerom/zerom-ai-benchmarks/35a4d21ba90247b8894a58d732b8d53d270522f6/commitments/2026-12-30-llm-reasoning-risk-gemini-arm-cap.txt) |

Each capture is of the record's own file, at the commit that added it. The four records of 21 and 22 December 2026 were captured on 22 December, after their evaluations had run; for those, the order of fingerprint and result rests on this repository's history.

## What a commitment establishes

A fingerprint published before the run establishes that our plan and settings were fixed before scoring. Each result builds on that record with its full evaluation protocol, the files and code that recompute its scores and, where a benchmark's maintainers review entries, their review.
