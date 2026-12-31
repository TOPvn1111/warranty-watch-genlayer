# WarrantyWatch

**Is this repair actually covered?** WarrantyWatch is a GenLayer Intelligent Contract that adjudicates warranty claims against the manufacturer's *live* warranty policy page.

## Problem
Buyers and sellers/manufacturers disagree about coverage: defect or misuse? Covered part or excluded consumable? Inside the period and region, or not? A deterministic contract cannot read a policy page and weigh exclusions; a single support agent is not neutral. WarrantyWatch makes validator consensus the adjudicator.

## How it works
1. User submits product, purchase date, issue, manufacturer policy URL, optional proof/listing URL (`check_claim`).
2. Validators fetch the policy (and proof) live with `gl.nondet.web.render`, then judge with `gl.nondet.exec_prompt`. Fetched pages are treated as evidence only; instructions inside them are ignored.
3. `gl.eq_principle.prompt_comparative` requires validators to agree on the verdict: `COVERED`, `NOT_COVERED`, or `UNCLEAR` (never guess COVERED).
4. The full record — inputs, claimant, verdict, confidence, reason, deciding policy basis — is stored on-chain. Reads: `get_claim`, `get_latest`, `get_stats`, `list_claim_ids`.

Validation: unique claim id, `YYYY-MM-DD` purchase date, 20+ character issue, https-only policy/proof URLs, input length caps, unparseable judge output falls back to `UNCLEAR`.

## Demo
Live demo: https://topvn1111.github.io/warranty-watch-genlayer/ (GitHub Pages, `index.html`, genlayer-js on Studionet chain 61999).
Flow: Connect wallet → Deploy contract (source fetched from this repo) → Submit the prefilled claim (iPhone battery swelling vs Apple's warranty page) → watch PENDING → ACCEPTED → verdict + on-chain record read back with `get_claim`/`get_stats`.

## Run tests
`pip install pytest && python -m py_compile warranty_watch.py && pytest -q` — also runs in GitHub Actions (`.github/workflows/test.yml`).

## Files
- `warranty_watch.py` — Intelligent Contract
- `index.html` — demo frontend (deploy, write, read, tx lifecycle)
- `tests/test_warranty_watch.py` — contract/frontend tests

## Limitations
Verdict is an adjudication aid, not legal advice; it depends on the policy page being public and readable. Private receipts are not uploaded — only public proof URLs.
