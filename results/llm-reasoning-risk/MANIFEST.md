# LLM reasoning risk: the released files

Nothing here was fitted or newly scored for the release, except two readings of answers already on record: the lost-sales error by product group (Q1), and the campaign-lift scores gathered into one file.

## Not in this folder, and why

- **The test files and their truth.** Releasing them would let a later system be tuned to them. Their fingerprints are in `commitments/test-files.txt`.
- **The arms' answer files and Sonnet's transcripts.** Large, and the transcripts show the host machine's paths. They can be shown to a reviewer.
- **The pre-registration document.** It names how axon is built. Its fingerprints are in `commitments/pre-registration.txt`.
- **axon's models, settings and code.** Not published.
- **Development runs.** Sonnet's 48 development runs and axon's development scores set a stopping bar and are described in the Protocol; they are not results.

## Files

| File | Size | SHA-256 | What it is |
|---|---:|---|---|
| `README.md` | 18 KB | `942d9b50554ad5bd9dc9c2738c4d9aa83d81e70683615cd0819c6abaae56265c` | the summary page |
| `FULL-RESULTS.md` | 10 KB | `3c040da4db802f3463b00d70e5058c3940c420fd307fcd0e63b6ae8059609e2e` | every table, written from expected.json |
| `PROTOCOL.md` | 13 KB | `c4be62d3682632db7450d15f27b62e73c766de778b937f881f93456528dc2023` | how the test was built and scored |
| `LICENSE-NOTE.md` | 1 KB | `ec560269ef318a0050cf2abf0ab13a1959ab0edef5504a3182672fa704595577` | licence and credit |
| `score.py` | 18 KB | `9219e7499e66158c50f0d0e7b2de553d15013a43c2e8d94d20fae06c0d5c0ff7` | written for this release; standard library only; no axon code |
| `expected.json` | 19 KB | `15341f7e7baa0c0257f9901e758874a441ddfcf9c08007e0c1ed8bcb034e7700` | score.py's figures, for --expected |
| `SCORE-OUTPUT.txt` | 28 KB | `3bbac4220a00ae9c71dab4f8a713bb721125999e5b7fabdeb45462b00244f63b` | score.py's printed output |
| `scores.json` | 63 KB | `706f82b475e301ba52d925854a357d4229e8bd8a7b67f5f6993df648d1857ea3` | per-run scores, stock-out file (Q1, Q2, Q3) |
| `scores_promo.json` | 31 KB | `06efa2700e69016a3b3d37128d38bbf2fa3a9cccff316f4c71124eac8661be2f` | per-run scores, campaign lift (c1, c2) |
| `scores_unit_sonnet.json` | 33 KB | `61f76d4fa558bd5b1e3380c245ec4fe903820f0d4064b0fb590d3d0900bd20bb` | per-run scores, u1 to w4, Sonnet 5.6 |
| `scores_unit_axon.json` | 7 KB | `e104fb2f1b8e34697f5f347574e9dc44ad77b635cbeba969443b5a0c57f82d92` | per-file scores, u1 to w4, axon |
| `commitments/pre-registration.txt` | 2 KB | `0715aa7819a9aea11f4e2c7d64829e7bcbba8019a870b35a3682ea4c5e832d3a` | fingerprint of the pre-registration at each private commit |
| `commitments/test-files.txt` | 1 KB | `109dee8da0547a408abe5781eca3a1899480d7fd8e647f9d69b3debf5ebce19c` | fingerprints of the test files and truth files |

`MANIFEST.md` is not listed in itself.
