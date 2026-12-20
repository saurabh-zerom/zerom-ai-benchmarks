# Commitments

A commitment is a fingerprint of a file, published before we score a result. It shows that the file existed, in exactly that form, before the result was known.

## What we commit

For each scored evaluation, two files:

- **The pre-registration.** It names the benchmark, the data used for fitting and for selection, the data held out, the metric, and what will count as success.
- **The frozen settings.** The exact configuration that produces the result.

## How it works

1. We compute the SHA-256 fingerprint of each file.
2. We add one line per file to a commitment record in this folder and push it. The time GitHub records for that push is the date of the commitment.
3. We run the evaluation, once.
4. We publish the pre-registration with the result. The settings file stays private where it would describe the method; its fingerprint still shows that it did not change.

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

The output must equal the line in the record. Then open the record's history on GitHub and confirm that it was pushed before the result was published.

## What a commitment does not show

It shows that our plan and settings were fixed before scoring. It does not show how the settings were chosen, and it cannot rule out every way of going wrong. That is why each result also states its protocol in full and, where possible, is confirmed by the benchmark's own maintainers.
