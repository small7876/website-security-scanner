# Website Security Scanner

A simple Python tool to check website security headers.

## What it checks

- Status code of the website
- Strict-Transport-Security
- Content-Security-Policy
- X-Frame-Options
- X-Content-Type-Options
- Referrer-Policy
- Permissions-Policy

Each header is reported as `OK` if present, or `Not Ok` if missing.

## Requirements

- Python 3
- requests

Install the dependency:

```bash
pip install requests
```

## Usage

```bash
python scanner.py
```

Then enter the website URL when prompted, for example:

```text
Enter website URL: https://example.com
Status Code: 200
Strict-Transport-Security : OK
Content-Security-Policy : Not Ok
```
