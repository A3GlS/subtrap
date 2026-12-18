# Contributing

The easiest and most useful contribution: **add a merchant** to `subtrap/merchants.py`
(the words it shows up as on statements, plus its real cancel page). One line, one PR.

Other good first PRs: a CSV format from your bank that doesn't parse (share the header
row only, never real data), currencies, a nicer HTML report.

Run tests with `python -m unittest discover -s tests`. No dependencies, please; subtrap
should run on any Python 3.9+ with nothing installed.

**Never put real statements in issues or PRs.**
