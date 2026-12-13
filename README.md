# Azure FinOps & Governance Automation

[![FinOps](https://img.shields.io/badge/FinOps-Cost%20Optimization-00C853)](./runbooks/Get-FinOpsCostAnomaly.py)
[![Azure Policy](https://img.shields.io/badge/Azure%20Policy-Tag%20%26%20SKU%20Guardrails-0078D4?logo=microsoftazure&logoColor=white)](./policies/require-costcenter-tag.json)
[![Automation](https://img.shields.io/badge/Runbooks-PowerShell%20%2B%20Python-3776AB)](./runbooks/Invoke-IdleVmShutdown.ps1)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)

Production-ready **Azure FinOps automation runbooks** and **Governance Policy-as-Code** definitions designed to eliminate cloud waste, enforce mandatory cost-allocation tagging, detect spending anomalies, and automate off-hours VM deallocation and orphaned resource cleanup.

---

## FinOps Closed-Loop Architecture

```mermaid
flowchart LR
    Policy["Azure Policy (Mandatory Tags + Allowed SKUs)"] --> Usage["Azure Cost Management & Metrics"]
    Usage --> Anomaly["Cost Anomaly Detector (Python)"]
    Usage --> RightSize["Right-Sizing Advisor (Python)"]
    Usage --> Orphan["Orphaned Disk/IP Cleaner (PowerShell)"]
    Usage --> Snooze["Off-Hours VM Shutdown (PowerShell)"]
    Anomaly --> Action["Teams/Slack Alert + Budget Action Group"]
    RightSize --> Action
    Orphan --> Savings["Monthly FinOps Savings Report"]
    Snooze --> Savings
```

---

## Repository Structure

```text
azure-finops-governance-automation/
├── policies/
│   ├── budget-alert-policy.json
│   ├── require-costcenter-tag.json
│   └── restrict-vm-skus.json
├── runbooks/
│   ├── Clean-OrphanedResources.ps1
│   ├── Get-FinOpsCostAnomaly.py
│   ├── Invoke-IdleVmShutdown.ps1
│   └── Invoke-RightSizingReport.py
├── .gitignore
├── LICENSE
└── README.md
```

---

## Quick Start

```powershell
# Dry-run orphaned disk and unattached Public IP audit
.\runbooks\Clean-OrphanedResources.ps1 -SubscriptionId "<sub-id>" -WhatIf

# Shut down non-prod VMs tagged AutoShutdown=true outside business hours
.\runbooks\Invoke-IdleVmShutdown.ps1 -TargetTagName "AutoShutdown" -TargetTagValue "true" -DryRun
```

```bash
# Detect daily cost spikes > 25% over 14-day rolling baseline
python3 runbooks/Get-FinOpsCostAnomaly.py --subscription-id "<sub-id>" --threshold-pct 25
```
