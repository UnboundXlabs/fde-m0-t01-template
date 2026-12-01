# M0-T01 — The overdue report is wrong

An AI coding assistant wrote `invoices.py` for a finance-ops team. Its function
`overdue_report(records, as_of)` lists the invoices that are overdue on the `as_of` date and the
total still outstanding in each currency.

A reviewer on the finance team says the report is wrong: **invoices are flagged overdue a day
early.** The business rule is that **an invoice is overdue only after its due date has passed.**

The starter tests in `tests/` all pass.

## What to do

1. Find the bug and fix it.
2. Add a test that would have caught it. It should fail on the original code and pass on your fix.
3. Open a pull request in this repo with both changes and merge it.
4. Go back to the FDE Platform task and press **Submit**.

Your submission is graded by tests you can't see. They check that the overdue report is right on,
before and after the due date, that nothing that already worked has changed, and that your own
tests catch the original bug.

Keep the function name, its arguments and its return shape as they are, keep it in `invoices.py`,
and keep your tests in `tests/`.

## Run the tests

This repo opens in a Codespace with everything installed. From the terminal:

```bash
pytest
```

To set it up somewhere else, use Python 3.12 and `pip install -r requirements-dev.txt`.

All invoice data here is made up.
