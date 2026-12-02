# Python Network Programmability & Automation Architecture

A modular Python repository focused on RFC-compliant network signaling, Layer-2 VLAN auditing, Nornir multi-threaded inventory automation, and under-the-hood Python engineering mechanics. Built using logic-first design principles, strict PEP 8 formatting, and automated CI/CD verification.

---

## Core Repository Architecture

| Engineering Directory | Operational Focus & Verified Modules |
| :--- | :--- |
| **`01_Advanced_Network_Automation`** | RFC 9132 DDoS Open Threat Signaling (DOTS) client implementations, mitigation request handlers, and structured API payload workflows. |
| **`02_Computer_Science_Foundations`** | Core Python data structures, sequence manipulation, hash-map lookup tables, and deterministic control-flow patterns. |
| **`03_Custom_Protocol_Suites`** | Layer-2 VLAN rogue-port auditing utilities (`vlan_rogue_hunter.py`) and custom protocol state/payload schemas. |
| **`04_System_Automation_Scripts`** | Object-oriented infrastructure models, modular CLI utilities, exception-hardened validators, and foundational syntax drills. |
| **`05_Nornir_Automation_Frameworks`** | Multi-threaded network automation workflows utilizing Nornir inventory management, task runners, and structured configuration state checks. |
| **`06_Telemetry_Packet_Parsing`** | Structured telemetry parsing and network state extraction utilities. |
| **`tests`** | Automated `pytest` unit test suite validating edge-case handling, schema integrity, and deterministic outputs. |
| **`00_Design_Blueprints_Pseudocode`** | Language-agnostic logic gates, state-machine flowcharts, and architectural pseudocode drafted prior to implementation. |
| **`Assets`** | Reference syllabus outlines and architectural diagrams. |

---

## Engineering Standards & Quality Gates

Every module in this repository adheres to production software engineering hygiene:

* **Logic-First Architecture:** All scripts are architected in `00_Design_Blueprints_Pseudocode` before code implementation to verify edge cases and state transitions.
* **Automated Formatting & Static Checks:** Enforced locally via `.pre-commit-config.yaml` and remotely via GitHub Actions:
  * **`Black`** — Deterministic PEP 8 code formatting.
  * **`compileall`** — Bytecode compilation verification across all modules.
  * **`detect-secrets`** — Automated credential and token scanning prior to commit.
* **Zero-Trust Secret Hygiene:** No hardcoded credentials, API keys, or internal IP schemas are committed to version control.