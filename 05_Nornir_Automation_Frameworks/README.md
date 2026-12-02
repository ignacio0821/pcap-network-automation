# Multi-Vendor Infrastructure Automation Engine (Nornir & OOP Framework)

## Architectural Overview

This sub-package implements a modular, object-oriented network automation engine built on **Nornir v3** for multi-threaded inventory execution and structured device state validation. The architecture encapsulates inventory generation, task history tracking, and strict YAML schema compliance.

---

## Core Technology Stack

* **Orchestration Engine:** Nornir v3 (Multi-threaded task runner and inventory management)
* **Device Driver & Utilities:** `nornir-netmiko`, `nornir-utils`, and `TextFSM` / `ntc-templates`
* **Declarative Inventory:** YAML (`config.yaml` and `hosts.yaml` structured inventory mapping)
* **Runtime Standard:** Python 3.13+ with strict PEP 8 formatting (`Black`)

---

## Directory Contents

| File | Responsibility |
| :--- | :--- |
| **`nornir_inventory_factory.py`** | Core object-oriented inventory builder, task runner, and state auditor. |
| **`config.yaml`** | Nornir runner thread-pool configuration and inventory plugin settings. |
| **`hosts.yaml`** | Declarative target device inventory, platform definitions, and connection parameters. |

---

## Execution & Environment Initialization

### 1. Initialize the Virtual Environment
From the repository root, create and activate your virtual environment and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate          # Linux / macOS
# .venv\Scripts\activate           # Windows (PowerShell / CMD)
pip install -r requirements.txt
```

### 2. Execute the Nornir Inventory & Task Runner
Navigate to `05_Nornir_Automation_Frameworks/` and run the module:

```bash
cd 05_Nornir_Automation_Frameworks
python nornir_inventory_factory.py
```

---

## Defensive Engineering Implementation

* **Encapsulation via Name Mangling:** Internal device task history tables are protected using private attributes (`__task_history`) to prevent unintended external mutation.
* **Decoupled State Auditing:** Programmatic control-flow loops evaluate network inventory objects dynamically at runtime without coupling business logic to raw CLI transport.
* **Zero-Trust Credential Hygiene:** No live device passwords, secrets, or production IP addresses are stored in `hosts.yaml` or `config.yaml`.