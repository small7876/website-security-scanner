# Website Security Scanner

A simple Python tool to check website security headers.

## Features

- Automatically adds `https://` if you enter a URL without `http://` or `https://`
- Checks whether the website uses HTTPS
- Shows the status code of the website
- Checks 6 security headers and reports each as `OK` or `Not Ok`
- Gives a security score out of 6, for example `Score: 4/6`
- Saves the full result, including the score, to `report.txt`

## What it checks

- HTTPS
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

Then enter the website URL when prompted. You can enter it with or without `https://`, for example:

```text
Enter website URL: example.com
HTTPS: OK
Status Code: 200
Strict-Transport-Security : OK
Content-Security-Policy : Not Ok
Score: 1/6
Report saved to report.txt
```
- server , cookies and final URL check