# Clara AI Automation Pipeline

## Overview

This project implements an automation pipeline that converts customer call transcripts into a deployable AI voice agent configuration.

The pipeline simulates Clara’s onboarding workflow:

Demo Call → Extract Business Rules → Generate Retell Agent Draft → Onboarding Update → Agent Revision.

The system is fully automated and runs locally using zero-cost tools.

---

# Architecture

The pipeline consists of two main workflows.

### Pipeline A — Demo Call → Preliminary Agent

Input:
Demo call transcript

Process:
1. Extract structured data
2. Generate account memo JSON
3. Generate Retell agent configuration
4. Store outputs

Output:
v1 agent configuration

---

### Pipeline B — Onboarding → Agent Update

Input:
Onboarding transcript

Process:
1. Extract updates
2. Update memo JSON
3. Generate v2 agent configuration
4. Create change log

Output:
v2 agent configuration

---

# Project Structure

clara_agent_pipeline
│
├── dataset
│ ├── demo_calls
│ └── onboarding_calls
│
├── scripts
│ ├── schema.py
│ ├── extract_demo_data.py
│ ├── generate_agent_prompt.py
│ ├── apply_onboarding_update.py
│ ├── changelog_generator.py
│ ├── run_pipeline.py
│ └── process_dataset.py
│
├── outputs
│ └── accounts
│
├── workflows
│ └── pipeline_overview.md
│
└── README.md


---

# How to Run

Install dependencies:

```
pip install -r requirements.txt
```

Run the dataset pipeline:

```
python scripts/process_dataset.py
```

---

# Outputs

The system generates outputs for each account:

```
outputs/accounts/account_001
│
├── v1
│   ├── memo.json
│   └── agent_spec.json
│
├── v2
│   ├── memo.json
│   └── agent_spec.json
│
└── changelog.json
```

---

# Account Memo JSON

Each account memo contains:

- account_id
- company_name
- business_hours
- services_supported
- emergency_definition
- routing rules
- call transfer rules
- integration constraints
- questions_or_unknowns

---

# Retell Agent Draft

The generated agent configuration includes:

- agent name
- voice style
- system prompt
- business hours configuration
- emergency routing rules
- call transfer protocol
- fallback behavior

---

# Automation Features

- Batch processing of dataset
- Idempotent pipeline
- Versioned agent configuration
- Change tracking between v1 and v2

---

# Limitations

- Extraction uses rule-based parsing
- Real deployments would use an LLM extraction step
- Integration with Retell APIs is mocked as JSON output

---

# Future Improvements

- Use LLM extraction for higher accuracy
- Add UI dashboard for account management
- Add automated validation of routing rules
- Integrate directly with Retell API