<p align="center">
  <img src="https://raw.githubusercontent.com/kongali1720/KongWallet-Payment-Gateway-API/main/kop_surat.jpg" width="100%" alt="KONGALI1720 Official Header">
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/kongali1720/kongali1720/main/kongali1720-github-profile-banner.png" width="100%" alt="KONGALI1720 Banner">
</p>

<h1 align="center">⚡ Awesome AppSec, FinTech & Web3 Security</h1>

<p align="center">
  <strong>Curated Security Resources & Audit Checklists for APIs, Payment Gateways, Settlement Systems, Smart Contracts, and Production Hardening</strong>
</p>

<p align="center">
  <a href="https://github.com/kongali1720">
    <img src="https://img.shields.io/badge/Maintainer-KONGALI1720-0D1117?style=for-the-badge&logo=github&logoColor=00FF41" alt="Maintainer">
  </a>
  <img src="https://img.shields.io/badge/Domain-AppSec%20%7C%20FinTech%20%7C%20Web3-00FF41?style=for-the-badge" alt="Domain">
  <a href="https://github.com/kongali1720/awesome-appsec-web3-security/actions/workflows/link-checker.yml">
    <img src="https://img.shields.io/github/actions/workflow/status/kongali1720/awesome-appsec-web3-security/link-checker.yml?style=for-the-badge&label=Links%20Audit&logo=githubactions&logoColor=white" alt="Links Audit">
  </a>
  <a href="#-contributing">
    <img src="https://img.shields.io/badge/PRs-Welcome-00FF41?style=for-the-badge&logo=git&logoColor=0D1117" alt="PRs Welcome">
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License">
  </a>
</p>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=17&pause=1000&color=00FF41&center=true&vCenter=true&width=780&lines=API+%26+Payment+Gateway+Hardening+%7C+Webhook+Integrity;Smart+Contract+Static+Analysis+%26+Fuzzing+%7C+EVM+Security;Ledger+Consistency+%7C+TLS+%26+Cloud+Access+Controls" alt="Typing SVG">
</p>

> [!IMPORTANT]
> **Awesome AppSec, FinTech & Web3 Security** is an open curated list and practical audit baseline built for security researchers, backend and blockchain engineers, and DevSecOps teams.

> [!WARNING]
> All tools, databases, and checklists in this repository are intended strictly for defensive security research, internal audits, and authorized security testing.

---

## 🧭 Table of Contents

- [Security Architecture](#-security-architecture--audit-workflow)
- [Automated Security Controls](#-automated-security-controls)
- [1. API, Auth & Payment Gateway Security](#-1-api-auth--payment-gateway-security)
- [2. Smart Contract & EVM Audit Tools](#-2-smart-contract--evm-audit-tools)
- [3. Threat Intelligence, CVE & Exploit Feeds](#-3-threat-intelligence-cve--exploit-feeds)
- [4. Server, TLS, Container & Runtime Hardening](#-4-server-tls-container--runtime-hardening)
- [5. Security Standards & Audit Methodologies](#-5-security-standards--audit-methodologies)
- [6. Pre-Production Security Audit Checklist](#-6-pre-production-security-audit-checklist)
- [7. Contributing](#-7-contributing)
- [Support the Project](#-support-the-project)

---

## 🏗️ Security Architecture & Audit Workflow

The following architecture illustrates a defense-in-depth security workflow across API infrastructure, financial integrity, blockchain security, and production environments.

```mermaid
flowchart TB
    U(["👨‍💻 Security Engineer"])
    G["📚 Security Resources & Standards"]

    subgraph API["🔐 API & Payment Security"]
        A["API Gateway"]
        B["Authentication & Authorization"]
        C["Rate Limiting & Input Validation"]
        D["Webhook Signature Verification"]
    end

    subgraph FIN["💳 Financial Integrity"]
        E["Payment Processing"]
        F["Idempotency & Replay Protection"]
        H["Double-Entry Ledger"]
        I["Settlement & Reconciliation"]
    end

    subgraph WEB3["⛓️ Web3 & Smart Contract"]
        J["Solidity Contracts"]
        K["Slither Static Analysis"]
        L["Foundry Fuzz & Invariant Testing"]
        M["Access Control & CEI"]
    end

    subgraph INFRA["🛡️ Infrastructure & Runtime"]
        N["TLS 1.2+ / HTTPS"]
        O["Container & OS Hardening"]
        P["Secrets Management"]
        Q["Monitoring & Incident Response"]
    end

    subgraph AUDIT["✅ Security Audit Pipeline"]
        R["Threat Modeling"]
        S["Automated Security Testing"]
        T["Manual Code Review"]
        V["Risk Assessment"]
        W["Remediation & Retesting"]
        X(["🚀 Production Readiness"])
    end

    U --> G
    G --> R

    R --> A
    A --> B --> C --> D
    D --> E --> F --> H --> I

    G --> J
    J --> K --> L --> M

    G --> N
    N --> O --> P --> Q

    D --> S
    H --> S
    M --> S
    Q --> S

    S --> T --> V --> W --> X

    classDef entry fill:#0D1117,stroke:#00FF41,color:#00FF41,stroke-width:2px
    classDef api fill:#102A43,stroke:#00BFFF,color:#FFFFFF
    classDef finance fill:#332500,stroke:#FFD700,color:#FFFFFF
    classDef web3 fill:#251044,stroke:#B57AFF,color:#FFFFFF
    classDef infra fill:#132E25,stroke:#00C896,color:#FFFFFF
    classDef audit fill:#172554,stroke:#60A5FA,color:#FFFFFF
    classDef success fill:#064E3B,stroke:#34D399,color:#FFFFFF,stroke-width:3px

    class U,G entry
    class A,B,C,D api
    class E,F,H,I finance
    class J,K,L,M web3
    class N,O,P,Q infra
    class R,S,T,V,W audit
    class X success
```

**Architecture Objective:** Establish a defense-in-depth security workflow covering API exposure, financial transaction integrity, smart contract assurance, infrastructure hardening, and production readiness.

---

## 🛡️ Automated Security Controls

The repository uses an automated security pipeline to improve
software supply-chain visibility and workflow assurance.

| Workflow | Security Function |
|---|---|
| [Secret Scanning](.github/workflows/secret-scan.yml) | Gitleaks secret detection |
| [GitHub Actions Security Audit](.github/workflows/zizmor.yml) | Zizmor workflow analysis |
| [OSV Dependency Scan](.github/workflows/osv-scanner.yml) | Dependency vulnerability scanning |
| [Dependency Review](.github/workflows/dependency-review.yml) | Pull request dependency review |
| [SBOM Generation](.github/workflows/sbom.yml) | SPDX inventory, signed provenance, quality scorecard, and dependency intelligence |
| [OpenSSF Scorecard](.github/workflows/scorecard.yml) | Supply-chain security assessment |
| [Trivy Filesystem Scan](.github/workflows/trivy-filesystem.yml) | Vulnerability, misconfiguration, secret, and license scanning |
| [License Compliance](.github/workflows/license-compliance.yml) | ScanCode license and copyright identification |

See [SBOM Quality & Supply Chain Intelligence](docs/security/SBOM-QUALITY-INTELLIGENCE.md), See [AppSec Pipeline Documentation](docs/security/APPSEC-PIPELINE.md)
and [Security Policy](SECURITY.md).

**Coverage note:** Dependency scanners require supported manifests or
lockfiles. Trivy filesystem scanning does not replace container image
scanning. License detection and copyright findings require human review.
An SBOM only inventories components detected by its generator.

---

## 🔐 1. API, Auth & Payment Gateway Security

Resources for securing APIs, authentication systems, payment gateways, and backend services.

| Resource | Description |
|---|---|
| [OWASP API Security Top 10](https://owasp.org/API-Security/) | Primary security risks affecting REST, GraphQL, and microservice APIs, including BOLA/IDOR and rate limiting. |
| [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) | Actionable guides for authentication, session management, cryptographic signatures, and input validation. |
| [Nuclei](https://github.com/projectdiscovery/nuclei) | YAML-template vulnerability scanner for exposed endpoints, misconfigurations, and known CVEs. |
| [httpx](https://github.com/projectdiscovery/httpx) | HTTP toolkit for probing hosts, response headers, status codes, and technology stacks. |

## ⛓️ 2. Smart Contract & EVM Audit Tools

Tools for analyzing Solidity contracts, identifying vulnerabilities, and validating blockchain application security.

| Resource | Description |
|---|---|
| [Slither](https://github.com/crytic/slither) | Static analysis framework for Solidity and Vyper. |
| [Foundry](https://github.com/foundry-rs/foundry) | Smart contract testing, gas profiling, fuzzing, and invariant testing. |
| [SWC Registry](https://swcregistry.io/) | Smart contract weakness classification and remediation guidance. |
| [Mythril](https://github.com/ConsenSysDiligence/mythril) | EVM bytecode security analysis using symbolic execution. |

## 🛡️ 3. Threat Intelligence, CVE & Exploit Feeds

Security intelligence resources for identifying threats, vulnerabilities, and software supply-chain risks.

| Resource | Description |
|---|---|
| [MITRE ATT&CK](https://attack.mitre.org/) | Knowledge base of adversary tactics and techniques. |
| [NIST NVD](https://nvd.nist.gov/) | Vulnerability database providing CVE records and severity metrics. |
| [GitHub Advisory Database](https://github.com/advisories) | Security advisories for open-source packages. |
| [OSV Database](https://osv.dev/) | Open-source vulnerability database for automated dependency triage. |

## 🖥️ 4. Server, TLS, Container & Runtime Hardening

Resources for infrastructure security, Linux hardening, TLS configuration, and container protection.

| Resource | Description |
|---|---|
| [Lynis](https://github.com/CISOfy/lynis) | Security auditing tool for Unix and Linux systems. |
| [testssl.sh](https://github.com/testssl/testssl.sh) | CLI tool for inspecting TLS protocols, cipher suites, and certificates. |
| [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks) | Security configuration guidelines for operating systems, cloud platforms, and containers. |

## 📖 5. Security Standards & Audit Methodologies

Structured references for security assessments, penetration testing, and secure application development.

| Resource | Description |
|---|---|
| [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/) | Structured methodology for web application and API security testing. |
| [PortSwigger Web Security Academy](https://portswigger.net/web-security) | Interactive labs covering common and advanced web vulnerabilities. |
| [HackTricks](https://book.hacktricks.wiki/) | Technical security notes covering penetration testing and infrastructure assessments. |

---

## ✅ 6. Pre-Production Security Audit Checklist

Use this checklist as a baseline before deploying applications and financial infrastructure into production.

### 🔑 API & Authentication

- [ ] Enforce strict object-level and function-level authorization (BOLA/BFLA) on every endpoint.
- [ ] Validate and sanitize request parameters, headers, and multipart file uploads.
- [ ] Apply per-IP and per-API-key rate limiting on login, OTP, payout, and webhook endpoints.
- [ ] Store secrets, API keys, and signing keys in secure environment vaults.
- [ ] Never hardcode credentials in source code or Git history.

### 💳 Payment Gateway, Webhook & Ledger Integrity

- [ ] Verify incoming webhook signatures using HMAC-SHA256 or asymmetric signatures.
- [ ] Use constant-time comparison for signature verification.
- [ ] Reject replayed webhook events using timestamp tolerance and event deduplication.
- [ ] Enforce idempotency keys on payout, hold, release, and settlement endpoints.
- [ ] Wrap balance holds, releases, and ledger entries inside atomic database transactions.
- [ ] Enforce strict transaction state-machine transitions.
- [ ] Implement reconciliation between internal ledgers and external payment providers.

### ⛓️ Smart Contract & Web3 Security

- [ ] Follow the Checks-Effects-Interactions (CEI) pattern.
- [ ] Apply ReentrancyGuard where appropriate.
- [ ] Lock Solidity compiler versions.
- [ ] Verify role-based access controls on privileged functions.
- [ ] Validate zero-address inputs, token decimal precision, and integer rounding.
- [ ] Run Slither static analysis before deployment.
- [ ] Execute Foundry fuzz and invariant tests.
- [ ] Review deployment permissions and emergency controls.

### 🖥️ Infrastructure, TLS & Runtime

- [ ] Enforce TLS 1.2+ / TLS 1.3 with strong cipher suites.
- [ ] Configure HSTS headers for HTTPS applications.
- [ ] Restrict SSH access to key-based authentication.
- [ ] Disable direct root login and enforce firewall allowlists.
- [ ] Run containers and backend services as non-root users.
- [ ] Apply minimal filesystem and service permissions.
- [ ] Centralize logs and monitor critical security events.
- [ ] Maintain incident-response and recovery procedures.

---

## 🤝 7. Contributing

Contributions from security researchers, developers, and DevSecOps engineers are welcome.

1. **Fork** this repository to your GitHub account.
2. Create a feature branch:

   ```bash
   git checkout -b feat/add-security-tool
   ```

3. Add your entry under the appropriate category:

   ```markdown
   * [Tool Name](https://url) — Concise description of its security purpose.
   ```

4. Verify the accuracy and relevance of your submission.
5. Open a **Pull Request** explaining why the resource belongs in this collection.

All contributions should focus on legitimate security research, defensive engineering, and authorized testing.

---

## ☕ Support the Project

If this project has helped your research, learning, or security operations, consider supporting its continued development.

<p align="center">
  <a href="https://www.paypal.com/paypalme/bungtempong99">
    <img src="https://img.shields.io/badge/☕-Support_Development-FFDD00?style=for-the-badge&logo=buymeacoffee&logoColor=000000" alt="Support Development">
  </a>
</p>

Your support helps sustain development, improve documentation, maintain existing projects, build new tools, and dedicate more time to open-source work.

---

<p align="center">

### BUILD · SECURE · ANALYZE · INNOVATE

**Maintained by [KONGALI1720](https://github.com/kongali1720)**

*AppSec · FinTech · Web3 · Cybersecurity*

</p>
