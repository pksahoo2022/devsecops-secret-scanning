
# DevSecOps Secret Scanning

Sample Python application implementing automated
secret scanning using Gitleaks and GitHub Actions.

## Security Tool

- Gitleaks

## Pipeline

1. Checkout source code
2. Scan repository for exposed secrets
3. Fail pipeline if secrets are detected

## Test

A dummy hardcoded password is intentionally included
in src/database.py for testing.

Never use real credentials in this project.
