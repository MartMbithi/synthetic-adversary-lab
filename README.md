
# Synthetic Adversary Lab (SAL)

> Authorized Defensive Simulation Framework for Public-Facing Web Applications

Synthetic Adversary Lab is a **Python-based defensive testing framework** designed to help engineers
validate bot resistance, form abuse controls, and application-layer defenses **before production release**.

This tool simulates *non-evasive, authorized adversarial behavior* against your own systems to ensure
that WAF rules, honeypots, CSRF protections, rate limits, and email verification controls are functioning
as intended.

---

## 🚨 Legal & Ethical Notice

This framework **MUST ONLY** be used against:
- Systems you own, **or**
- Systems for which you have **explicit written authorization**

The framework intentionally:
- Does NOT bypass CAPTCHAs
- Does NOT evade WAFs
- Does NOT impersonate real users
- Does NOT perform exploit payload injection

Misuse of this framework is solely the responsibility of the operator.

---

## Core Capabilities

### 1. Form Discovery
- Automatically scans target URLs
- Detects and enumerates all HTML forms
- Extracts:
  - form actions
  - HTTP methods
  - input names and types
  - CSRF token indicators

### 2. Synthetic Payload Generation
- Generates randomized, mock input data
- Type-aware generation (email, password, text)
- Safe boundary testing only

### 3. CSRF Validation Testing
- Detects CSRF tokens
- Submits payloads with discovered tokens
- Enables replay validation analysis via backend correlation

### 4. Honeypot & Bot Trap Validation
- Supports hidden-field detection
- Validates early-exit logic on server side

### 5. Rate & Burst Simulation
- Controlled request bursts
- Used to validate:
  - WAF throttling
  - backend rate limits
  - silent drop mechanisms

### 6. Environment Safety Controls
- Explicit runtime environment selection:
  - dev
  - staging
  - prod
- Production execution requires typed authorization

### 7. Telemetry & Reporting
- Structured JSON telemetry
- Event-level timestamps
- HTML report generation for audits and reviews

---

## Architecture Overview

```
synthetic-adversary-lab/
├── main.py
├── engine/
│   ├── entry.py
│   ├── scanner.py
│   ├── generator.py
│   ├── submitter.py
│   ├── rate_runner.py
│   ├── telemetry.py
│   ├── report.py
│   └── ui.py
├── php_hooks/
│   └── README.md
├── requirements.txt
└── README.md
```

---

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

You will be prompted to:
1. Select execution environment
2. Enter an authorized target URL

Telemetry will be written to:
```
telemetry.json
```

An HTML report can be generated from the telemetry data.

---

## PHP Defensive Correlation (Recommended)

To maximize value, instrument your PHP backend to log:
- request_id
- honeypot_triggered
- csrf_valid
- rate_limit_bucket
- waf_action
- environment

This allows precise correlation between external simulation and internal defenses.

---

## Intended Audience

- Software Engineers
- Application Security Engineers
- DevSecOps Teams
- Security-Conscious Founders

---

## Philosophy

> “You cannot defend what you have never simulated.”

Synthetic Adversary Lab exists to shift bot defense testing **left**—
from production firefighting to intentional, measurable pre-production validation.

---

## Roadmap (Optional)
- CI/CD gating
- PDF report export
- Defense regression diffing
- Visualization dashboards
- Plugin-based scenario engine

---

## Author

Internal Security Engineering Tooling  
Use responsibly.
