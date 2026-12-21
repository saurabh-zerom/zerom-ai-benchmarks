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

## How to check one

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

The commit that added these four records was captured at 12:22 UTC the same day: [archive](https://web.archive.org/web/20261220122242/https://github.com/saurabh-zerom/zerom-ai-benchmarks/commit/c89f5b7ac03fa9f6602a4e8c09f0495b75ae7338).

## What a commitment does not show

It shows that our plan and settings were fixed before scoring. It does not show how the settings were chosen, and it cannot rule out every way of going wrong. That is why each result also states its protocol in full and, where possible, is confirmed by the benchmark's own maintainers.
