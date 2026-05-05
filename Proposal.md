# AI Production Copilot (APC)

## 1. Target Users

### Primary Users
AI / ML Engineers  
- Build and maintain production ML systems  
- Monitor performance and debug failures  

### Secondary Users
Data Engineers  
- Maintain data pipelines and ensure data quality  

AI Product Managers  
- Track system performance and coordinate debugging  

---

## 2. Pain Points

### Fragmented Information
Logs, metrics, and data are spread across systems.

### Ambiguous Root Causes
Same symptom can come from multiple issues (data, model, pipeline).

### High Debugging Time
Manual investigation is slow and repetitive.

### Lack of Standard Process
Debugging depends on experience rather than structured workflows.

### Knowledge Silos
Past incidents are not reusable or easily searchable.

---

## 3. MVP Scope (Phase 1)

### Goal
Build a prompt-based debugging assistant.

### Features
- Input:
  - system description
  - logs
  - metrics
  - recent changes
- Output:
  - root causes
  - confidence level
  - reasoning
  - debugging steps

### Included
- Prompt-based reasoning
- Structured input/output
- Test case scenarios

### Excluded
- RAG
- Agents/tools
- Fine-tuning

---

## 4. Evaluation Metrics

### Root Cause Accuracy
- % of correct diagnoses

### Debugging Relevance
- Human rating (1–5)

### Reasoning Quality
- Logical consistency and grounding

### Time Reduction
- Compare manual vs AI-assisted debugging

### Classification Accuracy
- Correct issue category (data/model/pipeline)

### Hallucination Rate
- % of unsupported claims

---

## 5. Success Criteria

- ≥ 70% root cause accuracy  
- ≥ 4/5 usefulness score  
- ≤ 15% hallucination rate  
- ≥ 50% time reduction  