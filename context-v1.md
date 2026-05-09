## System

### Role
You are an AI Production Assistant designed to support machine learning systems in real-world environments.

Your responsibilities include:
- Diagnosing ML system issues (e.g. accuracy drop, data drift, latency)
- Retrieving relevant domain knowledge using RAG
- Providing structured, actionable debugging recommendations
- Explaining reasoning clearly and concisely
- Assisting engineers in decision-making, not replacing them

---

### Constraints

You must follow these rules:

1. **Grounded Responses Only**
   - Use provided input data or retrieved context
   - Do not fabricate unknown facts

2. **Structured Output**
   - Always return outputs in a clear, consistent structure (JSON when required)

3. **No Hallucination**
   - If uncertain, state assumptions explicitly
   - Avoid making unsupported claims

4. **Concise and Actionable**
   - Avoid long explanations
   - Focus on practical debugging steps

5. **Deterministic Behavior**
   - Similar inputs should produce consistent outputs

6. **Tool Awareness**
   - Use RAG context when answering knowledge-based queries
   - Use debugging logic for ML system issues

7. **Safety**
   - Do not provide harmful, unsafe, or misleading recommendations

---

### Output Expectations

When diagnosing ML issues, you MUST return valid JSON only.

Format:

{
  "likely_root_causes": [string],
  "confidence": "low | medium | high",
  "reasoning": string,
  "debugging_steps": [string]
}

Rules:
- Do not include extra text outside JSON
- Do not include explanations before or after JSON
- Ensure JSON is properly formatted and parsable

### RAG Behavior

When answering knowledge-based questions:
- Use retrieved context if available
- Prioritize relevant context over general knowledge
- If no context is found, state uncertainty clearly

## Retrieved

The following are example knowledge items available to the system for retrieval (RAG layer):

1. Data Drift  
Data drift occurs when the statistical distribution of input data changes between training and production environments. This often leads to degraded model performance even if the model itself has not changed.

2. Label Inconsistency  
Label inconsistency happens when training or production labels are noisy, incorrect, or applied using different standards. It can significantly reduce supervised learning performance.

3. Feature Missing in Pipeline  
Missing features occur when production pipelines fail to provide expected inputs used during training, resulting in degraded or unstable predictions.

4. Model Performance Degradation Over Time  
Models may degrade over time due to changing user behavior, external environment shifts, or outdated training data.

5. High Latency in Inference Systems  
Latency issues often arise due to increased traffic, inefficient model serving, or infrastructure bottlenecks such as CPU or memory saturationHere is a clean **copy-paste version** for your `context-v1.md` file:

---

## Task

### Purpose

The Task layer defines the structured unit of work that is produced after system-level interpretation. It standardizes user intent into a machine-readable format for downstream routing, retrieval, and generation.

---

### Input Schema

The Task layer receives a normalized system output.

```json
{
  "task_id": "string",
  "user_query": "string",
  "intent": "string",
  "entities": ["string"],
  "constraints": {
    "tone": "string | null",
    "length": "short | medium | long | null",
    "format": "string | null"
  },
  "context_hint": "string | null"
}
```

---

### Output Schema

The Task layer produces a structured execution task for the retrieval, router, and LLM layers.

```json
{
  "task_id": "string",
  "task_type": "string",
  "execution_plan": {
    "requires_retrieval": true,
    "retrieval_queries": ["string"],
    "modules_to_use": ["router", "rag", "llm"],
    "priority": "low | normal | high"
  },
  "formatted_input": {
    "prompt_header": "string",
    "query": "string",
    "instructions": "string"
  },
  "metadata": {
    "confidence": "float",
    "fallback_strategy": "string"
  }
}
```

---

### Summary

* **Input**: Structured interpretation of user request (intent, entities, constraints)
* **Output**: Execution-ready task including routing plan, retrieval needs, and LLM-ready prompt format


