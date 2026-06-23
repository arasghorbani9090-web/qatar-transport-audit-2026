# Contributing

Thank you for considering a contribution. This repository accompanies a manuscript prepared for submission to Cambridge *Data & Policy*; the published numbers, tables, and figures in `paper/manuscript.pdf` are the manuscript's record of fact. Contributions are very welcome, but they are scoped accordingly.

## What contributions are welcome

- **Replication failures.** If you run the scripts in `code/` against the data in `data/` and any published figure or number does not regenerate, please open an issue describing exactly which value diverged, by how much, and the steps you ran.
- **Source corrections.** If you can show that an underlying source value differs from what this repository records — for example, the Wayback snapshot returns different numbers, or a `data.gov.qa` API endpoint now answers differently — please open an issue with the source URL, the retrieval date, and the divergent value.
- **Extension scripts.** Additional analyses that build on the released datasets (downstream demand-elasticity models, alternative change-point methods, cross-country comparisons) are welcome as forks or as pull requests against `code/`.
- **Documentation fixes.** Typos, broken links, ambiguous methodology descriptions, and missing column descriptions in [`docs/data_sources.md`](docs/data_sources.md) — pull requests directly.
- **Translation.** Arabic-language translation of the README or `docs/` pages would be a useful addition; please open an issue first to coordinate.

## What contributions are out of scope

- Changes to the scientific results, numbers, tables, or figures of `paper/manuscript.pdf`. The manuscript is the record of fact and will not be modified through this repository.
- Changes that would alter the meaning of any cited value without an accompanying source-side change.

## How to open an issue

Please use one of the templates under `.github/ISSUE_TEMPLATE/` if available. At a minimum, an issue should state:

1. Which file or figure the issue concerns.
2. What you observed.
3. What you expected.
4. The command, retrieval date, or source URL that produced the observation.

## How to open a pull request

1. Fork the repository.
2. Branch from `main` (`git checkout -b your-branch-name`).
3. Make the smallest possible change that addresses one issue.
4. Run the scripts you touched and confirm the output is unchanged for any value that should not change.
5. Open the PR against `main` with a description that references the issue it addresses.

## Code style

- Python 3.11+.
- Standard scientific-Python stack: `pandas`, `numpy`, `matplotlib`, `pdfplumber`, `osmnx`, `networkx`, `ruptures`, `scipy`, `requests`, `openpyxl`.
- Scripts are intentionally flat (no package structure). Keep them runnable as `python code/script_name.py`.
- Preserve the `source_url` and `retrieved_date` columns on every CSV.

## Data licensing

The data in this repository is released under CC-BY-4.0; the code under MIT. See [`LICENSE`](LICENSE) for the full text. Please preserve the attribution requirement of CC-BY-4.0 when redistributing the data, and please preserve attribution to the National Planning Council of the State of Qatar on any further redistribution of the PSA Foreign Trade microdata.

## Contact

For substantive research questions, please use the corresponding author contact in `paper/manuscript.pdf`. For repository-level issues, GitHub issues are preferred over email.

## Code of conduct

Be considerate and constructive. Discriminatory or harassing behaviour will not be tolerated and will result in removal from the issue tracker.
