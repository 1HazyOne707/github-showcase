# Security Policy

This is a personal showcase/learning repository, not production software --
but if you find a genuine security issue (e.g. a workflow with an exposed
secret, an injection vector in a script), please report it responsibly.

## Reporting

Open a GitHub issue with minimal public detail, or contact the repository
owner directly via GitHub, and I'll follow up to get more information
privately if needed.

## Supported Versions

This repository does not follow a formal versioning/support-window scheme --
only the latest state of `main` is maintained.


## Automated code scanning

CodeQL analyzes the repository's Python scripts, dashboard JavaScript, and GitHub Actions workflows on pull requests, pushes to `main`, and a weekly schedule. The workflow does not exclude source paths. The dashboard's JavaScript is stored in `docs/dashboard.js` so it is included in JavaScript analysis. Dynamic card values are inserted with DOM `textContent`, not parsed as HTML; CI also checks the source syntax with Node.js.

Review alerts in **Security → Code scanning**. Confirm the affected source location and relevant data flow before treating an alert as a vulnerability. For confirmed findings, open an issue or repair pull request with a reproducible description. Dismiss an alert only when it is a false positive or accepted risk, and record the specific reason in the dismissal. Do not add broad path exclusions to hide findings.
