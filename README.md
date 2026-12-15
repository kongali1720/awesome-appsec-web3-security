<p align="center">
  <img src="https://raw.githubusercontent.com/kongali1720/KongWallet-Payment-Gateway-API/main/kop_surat.jpg" width="100%" alt="KONGALI1720 Official Header">
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/kongali1720/kongali1720/main/kongali1720-github-profile-banner.png" width="100%" alt="KONGALI1720 Banner">
</p>

<h1 align="center">⚡ Awesome AppSec, FinTech & Web3 Security</h1>

<p align="center">
  <strong>Curated Security Resources for APIs, Payment Gateways & Settlement, Smart Contract Audits, and Production Hardening</strong>
</p>

<p align="center">
  <a href="https://github.com/kongali1720">
    <img src="https://img.shields.io/badge/Maintainer-KONGALI1720-0D1117?style=for-the-badge&logo=github&logoColor=00FF41" alt="Maintainer">
  </a>
  <img src="https://img.shields.io/badge/Domain-AppSec%20%7C%20FinTech%20%7C%20Web3-00FF41?style=for-the-badge&style=flat-square" alt="Domain">
  <a href="#contributing">
    <img src="https://img.shields.io/badge/PRs-Welcome-00FF41?style=for-the-badge&logo=git&logoColor=0D1117" alt="PRs Welcome">
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License">
  </a>
  <img src="https://img.shields.io/badge/Workflow-WSL2%20%7C%20Linux%20%7C%20Cloud-1F2937?style=for-the-badge&logo=linux&logoColor=00FF41" alt="Workflow">
</p>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=17&pause=1000&color=00FF41&center=true&vCenter=true&width=780&lines=API+%26+Payment+Gateway+Hardening+%7C+Webhook+Integrity;Smart+Contract+Static+Analysis+%26+Fuzzing+%7C+EVM+Security;Ledger+Consistency+%7C+TLS+%26+Cloud+Access+Controls" alt="Typing SVG" />
</p>

> [!IMPORTANT]
> **Awesome AppSec, FinTech & Web3 Security** is an open curated list built for security researchers, backend and blockchain engineers, and DevSecOps teams. Every section maps to practical workflows—covering API and payment integrity, smart contract auditing, threat intelligence, and server hardening.

> [!WARNING]
> All tools, databases, and references listed here are intended strictly for defensive security research, internal code/infrastructure audits, and authorized security testing.

---

## 🧭 Table of Contents

- [1. API, Auth & Payment Gateway Security](#-1-api-auth--payment-gateway-security)
- [2. Smart Contract & EVM Audit Tools](#-2-smart-contract--evm-audit-tools)
- [3. Threat Intelligence, CVE & Exploit Feeds](#-3-threat-intelligence-cve--exploit-feeds)
- [4. Server, TLS, Container & Runtime Hardening](#-4-server-tls-container--runtime-hardening)
- [5. Security Standards & Audit Methodologies](#-5-security-standards--audit-methodologies)
- [6. Contributing](#-6-contributing)

---

## 🔐 1. API, Auth & Payment Gateway Security

* **[OWASP API Security Top 10](https://owasp.org/www-project-api-security/)** — Primary security risks affecting REST, GraphQL, and microservice APIs, including broken object-level authorization and rate limiting.
* **[OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)** — Actionable implementation guides for authentication, session management, signature verification, and input validation.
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

<details>
<summary><strong>📌 Operational Audit Notes for WSL & Linux Environments</strong></summary>

* Keep testnets, staging environments, and private keys strictly isolated from production credentials and live settlement keys.
* Always test cryptographic signatures—such as HMAC webhook signatures or EIP-712/transaction signing domains—against replay attacks and timestamp drift.
* Audit third-party dependencies across Node.js, Python, Rust, and Go before tagging production releases.

</details>

## 📖 5. Security Standards & Audit Methodologies

* **[OWASP Web Security Testing Guide (WSTG)](https://owasp.org/www-project-web-security-testing-guide/)** — Structured methodology for testing web applications and APIs.
* **[PortSwigger Web Security Academy](https://portswigger.net/web-security)** — Free interactive labs and explanations covering common and advanced web security vulnerabilities.
* **[HackTricks](https://book.hacktricks.xyz/)** — Comprehensive security notes covering pentesting workflows, privilege escalation, and cloud/infrastructure checks.

---

## 🤝 6. Contributing

Contributions are welcome:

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

**KONGALI1720 — Open Source Ecosystem**

</div>

