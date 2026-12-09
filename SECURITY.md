# Research confidentiality and security

Do not commit or attach individual clinical data, raw questionnaires, SPSS or Excel source files, pseudonymised row-level exports, individual-score plotting inputs, sensitive logs, credentials or unreviewed aggregate outputs.

Use a private, authorised local workspace. The .gitignore is a safeguard, not a guarantee; inspect staged files and Git history before every push. Never force-add restricted files. GitHub Actions must use only code and non-sensitive synthetic inputs.

If sensitive material is accidentally committed, stop sharing the repository, inform the study team/data controller through approved channels, and follow the institution's incident procedure. Removing a file in a later commit does not erase its history. Do not describe the incident with participant details in a GitHub issue.

Report software vulnerabilities privately to the repository maintainer or corresponding author.
