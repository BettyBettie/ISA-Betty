# ISA - AI Production Copilot (Intelligent Study Assistant)

## Overview

ISA (Intelligent Study Assistant) is an AI-powered production debugging copilot designed to simulate real-world machine learning system failure diagnosis.

It analyzes ML system issues, identifies likely root causes, generates structured debugging recommendations, and evaluates model outputs using a reproducible scoring framework.

This project is built as an end-to-end AI engineering capstone covering system design, LLM integration, evaluation pipelines, and dashboard visualization.


## Problem Statement

Machine learning systems in production frequently fail due to:

- Data drift after deployment
- Feature pipeline failures
- Label inconsistencies
- Model degradation over time
- Infrastructure and latency issues

Debugging these issues is often time-consuming and manual.

ISA is designed to assist engineers by automatically analyzing system failures and producing structured diagnostic outputs.


## System Architecture

The system follows an end-to-end ML evaluation pipeline:

```

Test Cases (ML Failure Scenarios)
↓
AI Debug Engine (Mock / OpenAI API)
↓
Evaluation Engine (Scoring System)
↓
Evaluation Results (JSON)
↓
Visualization Layer (Charts)
↓
Report Generator (PDF)
↓
Streamlit Dashboard (Interactive UI)

```


## Features

### 1. AI Debugging Engine
- Analyzes ML system failure descriptions
- Identifies likely root causes
- Generates structured reasoning
- Provides debugging steps
- Supports mock mode and OpenAI API mode


### 2. Evaluation Framework
- Compares AI outputs against expected answers
- Scores outputs based on:
  - Structural correctness
  - Root cause alignment
  - Reasoning quality
- Produces normalized percentage scores


### 3. Batch Evaluation Pipeline
- Runs multiple test cases automatically
- Produces reproducible evaluation results
- Stores timestamped experiment outputs


### 4. Visualization System
- Generates score distribution charts
- Saves experiment visualizations
- Supports comparative analysis across runs


### 5. Automated Reporting
- Generates PDF reports from evaluation results
- Includes scores, metadata, and summaries
- Suitable for submission and documentation


### 6. Interactive Dashboard
- Built using Streamlit
- Displays evaluation results visually
- Allows inspection of individual test cases
- Supports live analysis of latest runs


### 7. One-Click Pipeline
The full system can be executed using:

```

python -m apc.run_pipeline

```

This triggers:
- Evaluation execution
- JSON output generation
- Chart creation
- PDF report generation


## Project Structure

```

APC/
│
├── apc/
│   ├── core/
│   │   └── debug_engine.py
│   │
│   ├── evaluation/
│   │   └── evaluator.py
│   │
│   ├── visualization/
│   │   └── plot_scores.py
│   │
│   ├── reports/
│   │   └── generate_report.py
│   │
│   ├── tests/
│   │   ├── test_case_1/
│   │   ├── test_case_2/
│   │   └── ...
│   │
│   ├── artifacts/
│   │   ├── evaluations/
│   │   ├── charts/
│   │   └── reports/
│   │
│   └── run_pipeline.py
│
├── dashboard/
│   └── streamlit_app.py
│
├── run_demo.py
├── requirements.txt
└── README.md

```


## Example Output

Final evaluation output includes:

- Overall score (percentage)
- Root cause predictions
- Structured debugging steps
- Reasoning explanation

Example:

```

Final Score: 88%
Root Causes:

* Data drift after dataset update
* Feature pipeline inconsistency

Debugging Steps:

* Check dataset distribution
* Validate feature integrity
* Compare training vs production metrics

```


## Tech Stack

- Python
- OpenAI API (optional)
- Streamlit (dashboard)
- Matplotlib (visualization)
- ReportLab (PDF generation)
- JSON-based evaluation system


## How to Run

### Install dependencies

```

pip install -r requirements.txt

```

### Run full pipeline

```

python -m apc.run_pipeline

```

### Launch dashboard

```

streamlit run dashboard/streamlit_app.py

```

### Run full demo

```

python run_demo.py

```


## Output Artifacts

After execution, generated outputs are stored in:

```

apc/artifacts/
├── evaluations/
├── charts/
├── reports/

```


## Engineering Highlights

This project demonstrates:

- End-to-end ML system design
- Evaluation framework engineering
- LLM integration (mock + API modes)
- Reproducible experiment pipelines
- Automated reporting systems
- Interactive AI dashboards


## Future Improvements

- FastAPI deployment layer
- Real-time log ingestion system
- LLM fine-tuning for domain-specific debugging
- CI/CD integration for evaluation pipelines
- Multi-model comparison framework

## Author

Betty

AI Engineer Project