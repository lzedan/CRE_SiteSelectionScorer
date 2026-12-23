# Security policy

## Reporting a vulnerability

Please report vulnerabilities privately through GitHub's **"Report a vulnerability"** button on this repository's Security tab (private vulnerability reporting). Do not open a public issue for security problems.

You can expect an acknowledgement within 7 days.

## Scope

In scope: the code in this repository (API, ETL, web app, infrastructure-as-code) and the public demo deployment built from it.

Out of scope: the upstream public data providers (FDOT, Florida DOR/FGIO, U.S. Census Bureau, Overture Maps Foundation) and denial-of-service testing against the demo.

## Leaked secrets

This repository should never contain secrets. If one is found, it is rotated first; history rewriting is a last resort.
