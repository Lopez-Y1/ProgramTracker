# Program deadline tracker

Public, read-only view of application dates and costs for graduate programs, certificates and fellowships.

- `index.html` is the page; `data.json` holds the programs.
- The data is edited in the private Claude version of the tracker and re-checked against official sites on the 1st and 15th of each month. Each check rebuilds `data.json` with `scripts/export_to_data.py`.
- Only public notes are published. Private notes, picks and statuses never leave the Claude version.
