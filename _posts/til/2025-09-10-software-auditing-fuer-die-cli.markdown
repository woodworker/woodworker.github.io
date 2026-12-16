---
layout: post
title: "Software Auditing für die CLI"
date: 2025-09-10
categories: til
tags: [python, sbom, sca]
---

## pip-audit
```
pip install pip-audit
pip-audit -r requirements.txt
```

Scans dependencies and reports CVEs.

Source: <https://github.com/pypa/pip-audit>

## OSV Scanner

```
osv-scanner --requirements=requirements.txt
```

Source: <https://github.com/google/osv-scanner>
