<p align="center">
  <img src="https://raw.githubusercontent.com/kongali1720/KongWallet-Payment-Gateway-API/main/kop_surat.jpg" width="100%" alt="KONGALI1720 Official Header">
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/kongali1720/kongali1720/main/kongali1720-github-profile-banner.png" width="100%" alt="KONGALI1720 Banner">
</p>

<h1 align="center">⚡ Awesome AppSec, FinTech & Web3 Security</h1>

<p align="center">
  <strong>Curated Security Resources & Audit Checklists for APIs, Payment Gateways & Settlement, Smart Contracts, and Production Hardening</strong>
</p>

<p align="center">
  <a href="https://github.com/kongali1720">
    <img src="https://img.shields.io/badge/Maintainer-KONGALI1720-0D1117?style=for-the-badge&logo=github&logoColor=00FF41" alt="Maintainer">
  </a>
  <img src="https://img.shields.io/badge/Domain-AppSec%20%7C%20FinTech%20%7C%20Web3-00FF41?style=for-the-badge" alt="Domain">
  <a href="https://github.com/kongali1720/awesome-appsec-web3-security/actions/workflows/link-checker.yml">
    <img src="https://img.shields.io/github/actions/workflow/status/kongali1720/awesome-appsec-web3-security/link-checker.yml?style=for-the-badge&label=Links%20Audit&logo=githubactions&logoColor=white" alt="Links Audit">
  </a>
  <a href="#-7-contributing">
    <img src="https://img.shields.io/badge/PRs-Welcome-00FF41?style=for-the-badge&logo=git&logoColor=0D1117" alt="PRs Welcome">
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License">
  </a>
</p>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=17&pause=1000&color=00FF41&center=true&vCenter=true&width=780&lines=API+%26+Payment+Gateway+Hardening+%7C+Webhook+Integrity;Smart+Contract+Static+Analysis+%26+Fuzzing+%7C+EVM+Security;Ledger+Consistency+%7C+TLS+%26+Cloud+Access+Controls" alt="Typing SVG" />
</p>

> [!IMPORTANT]
> **Awesome AppSec, FinTech & Web3 Security** is an open curated list and practical audit baseline built for security researchers, backend and blockchain engineers, and DevSecOps teams.

> [!WARNING]
> All tools, databases, and checklists in this repository are intended strictly for defensive security research, internal audits, and authorized security testing.

---

## 🧭 Table of Contents

- [1. API, Auth & Payment Gateway Security](#-1-api-auth--payment-gateway-security)
- [2. Smart Contract & EVM Audit Tools](#-2-smart-contract--evm-audit-tools)
- [3. Threat Intelligence, CVE & Exploit Feeds](#-3-threat-intelligence-cve--exploit-feeds)
- [4. Server, TLS, Container & Runtime Hardening](#-4-server-tls-container--runtime-hardening)
- [5. Security Standards & Audit Methodologies](#-5-security-standards--audit-methodologies)
- [6. Pre-Production Security Audit Checklist](#-6-pre-production-security-audit-checklist)
- [7. Contributing](#-7-contributing)

---

## 🔐 1. API, Auth & Payment Gateway Security

* **[OWASP API Security Top 10](https://owasp.org/www-project-api-security/)** — Primary security risks affecting REST, GraphQL, and microservice APIs, including BOLA/IDOR and rate limiting.
* **[OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)** — Actionable implementation guides for authentication, session management, cryptographic signature verification, and input validation.
* **[Nuclei](https://github.com/projectdiscovery/nuclei)** — Fast YAML-template vulnerability scanner for detecting exposed endpoints, misconfigurations, and known CVEs.
* **[httpx](https://github.com/projectdiscovery/httpx)** — Multi-purpose HTTP toolkit for probing live hosts, response headers, status codes, and technology stacks.

## ⛓️ 2. Smart Contract & EVM Audit Tools

* **[Slither](https://github.com/crytic/slither)** — Static analysis framework for Solidity and Vyper that flags reentrancy, access-control flaws, and risky patterns.
* **[Foundry](https://github.com/foundry-rs/foundry)** — Fast Rust-based smart contract toolchain for unit testing, gas profiling, and property/invariant fuzzing.
* **[SWC Registry](https://swcregistry.io/)** — Smart contract weakness classification catalog with vulnerable code examples and remediation guidance.
* **[Mythril](https://github.com/mythril-classic/mythril)** — Security analysis tool for EVM bytecode using symbolic execution, taint analysis, and control-flow checking.

## 🛡️ 3. Threat Intelligence, CVE & Exploit Feeds

* **[MITRE ATT&CK](https://attack.mitre.org/)** — Globally recognized knowledge base of adversary tactics, techniques, and procedures (TTPs) across enterprise and cloud environments.
* **[NIST NVD](https://nvd.nist.gov/)** — U.S. government vulnerability database providing CVE records, severity metrics, and patch references.
* **[GitHub Advisory Database](https://github.com/advisories)** — Curated advisories for open-source package vulnerabilities and supply-chain risks.
* **[OSV Database](https://osv.dev/)** — Distributed open-source vulnerability database designed for automated dependency triage.

## 🖥️ 4. Server, TLS, Container & Runtime Hardening

* **[Lynis](https://cisofy.com/lynis/)** — Security auditing tool for Unix and Linux systems to check configuration hardening and compliance posture.
* **[testssl.sh](https://github.com/drwetter/testssl.sh)** — Command-line tool for inspecting TLS/SSL protocols, cipher suites, and certificate configurations on servers.
* **[CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks)** — Consensus security configuration guidelines for operating systems, cloud platforms, containers, and databases.

## 📖 5. Security Standards & Audit Methodologies

* **[OWASP Web Security Testing Guide (WSTG)](https://owasp.org/www-project-web-security-testing-guide/)** — Structured methodology for testing web applications and APIs.
* **[PortSwigger Web Security Academy](https://portswigger.net/web-security)** — Free interactive labs and explanations covering common and advanced web security vulnerabilities.
* **[HackTricks](https://book.hacktricks.xyz/)** — Comprehensive security notes covering pentesting workflows, privilege escalation, and cloud/infrastructure checks.

---

## ✅ 6. Pre-Production Security Audit Checklist

### 🔑 API & Authentication
- [ ] Enforce strict object-level and function-level authorization (`BOLA`/`BFLA`) on every endpoint.
- [ ] Validate and sanitize all request parameters, headers, and multipart file uploads (MIME type, size limits, path traversal).
- [ ] Apply per-IP and per-API-key rate limiting on login, OTP, payout, and webhook endpoints.
- [ ] Store secrets, API keys, and signing keys strictly in environment vaults—never hardcoded in Git history.

### 💳 Payment Gateway, Webhook & Ledger Integrity
- [ ] Verify incoming webhook signatures (`HMAC-SHA256` or asymmetric signatures) using constant-time comparison.
- [ ] Reject replayed webhook events via timestamp tolerance windows and unique event/nonce deduplication.
- [ ] Enforce idempotency keys on all payout, hold, release, and settlement endpoints to prevent double spending.
- [ ] Wrap balance holds, releases, and ledger entries inside atomic database transactions with strict state-machine transitions.

### ⛓️ Smart Contract & Web3 Security
- [ ] Follow the **Checks-Effects-Interactions (CEI)** pattern and apply `ReentrancyGuard` on state-changing external calls.
- [ ] Lock Solidity compiler pragmas and verify role-based access controls (`Ownable` / `AccessControl`) on privileged functions.
- [ ] Validate zero-address inputs, token decimal precision, and integer rounding directions across transfers and fees.
- [ ] Run static analysis (`Slither`) and invariant/fuzz testing (`Foundry`) prior to testnet and mainnet deployment.

### 🖥️ Infrastructure, TLS & Runtime
- [ ] Enforce TLS 1.2+ / TLS 1.3 with strong cipher suites and HSTS headers (`testssl.sh` verified).
- [ ] Restrict SSH access to key-based authentication, disable root login, and enforce firewall allowlists.
- [ ] Run containers and backend services as non-root users with minimal filesystem permissions.

---

## 🤝 7. Contributing

1. **Fork** this repository to your GitHub account.
2. Create a feature branch (`git checkout -b feat/add-security-tool`).
3. Add your entry under the matching category using `* [Tool Name](https://url) — Concise description of its security purpose.`
4. Open a **Pull Request** explaining why the resource belongs in the list.

---

## ☕ Support the Project

If this project has helped your research, learning, or security operations, consider supporting its continued development.

<div align="center">

<a href="https://www.paypal.com/paypalme/bungtempong99">
<img src="https://img.shields.io/badge/☕-Support_Development-FFDD00?style=for-the-badge&logo=buymeacoffee&logoColor=000000">
</a>

</div>

Your support helps sustain development, improve documentation,
maintain existing projects, build new tools, and dedicate more time
to open-source work.

---

<div align="center">

### BUILD · SECURE · ANALYZE · INNOVATE
