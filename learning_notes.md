# Hurricane Intelligence — Learning Notes

**Student:** Lariza Amoros  
**Project:** Hurricane Fiona (2022)  
**Framework:** NVIDIA NOOA

## Knowledge Checkpoint 1 — Agentic AI

**1. What is the difference between an LLM and an AI agent?**

An LLM processes and generates language. An AI agent uses an AI model, instructions, tools, and external information to perform tasks within a defined environment.

**2. What is deterministic programming?**

Deterministic programming follows predefined instructions and produces the same output when given the same input under identical conditions.

**3. What is an AI hallucination?**

An AI hallucination occurs when a model generates plausible but incorrect or unsupported information.

**4. Why should numerical calculations be performed using Python instead of relying on an LLM?**

Python performs numerical calculations using explicit, reproducible instructions. LLMs can generate inaccurate numerical results because their outputs are probabilistic.

**5. What are two advantages and two disadvantages of multi-agent systems?**

Advantages:
- Specialized responsibilities.
- Additional validation of results.

Disadvantages:
- Increased execution time.
- Potential error propagation between agents.

## Knowledge Checkpoint 2 — Environment and NOOA Setup

**1. What is a Python virtual environment?**

An isolated environment that contains the dependencies required by a specific Python project.

**2. Why should dependencies not be installed globally?**

Global installations can introduce dependency conflicts between projects that require different package versions.

**3. Why should .venv be excluded from GitHub?**

Virtual environments contain locally installed dependencies, consume unnecessary storage, and can be recreated using requirements.txt.

**4. What is the purpose of requirements.txt?**

It lists the project's dependencies so other developers can reproduce the software environment.

**5. What is an LLM provider?**

A service that provides access to language models through an interface such as an API.

**6. What is the purpose of an API key?**

An API key authenticates requests and helps control access to a provider's services. It must be protected from unauthorized access.

## Knowledge Checkpoint 3 — Developing an AI Agent

**1. What is the purpose of the Agent class?**

The Agent class is the NOOA base class used to define specialized AI agents, encapsulating their instructions, behavior, and language model integration.

**2. What happens when an agentic method contains an ellipsis (...)?**

The ellipsis acts as a placeholder. When combined with an agent strategy, NOOA delegates the implementation to the language model at runtime.

**3. How does a docstring influence the agent's response?**

The docstring provides instructions that guide the model's interpretation, behavior, and expected output.

**4. What is the purpose of type annotations?**

Type annotations specify the expected input and output data types.

**5. What is the difference between a traditional method and an agentic method?**

A traditional method executes explicitly programmed logic. An agentic method can delegate its implementation to an LLM using instructions, type annotations, and an execution strategy.

**6. Why do we use async and await?**

The async keyword defines a coroutine. The await keyword suspends its execution while waiting for an asynchronous operation, allowing other asynchronous tasks to execute.

**7. Did the agent produce identical responses when you repeated a question?**

No. The responses varied in wording and detail while maintaining similar scientific concepts. LLMs generate probabilistic outputs and do not necessarily produce identical responses to the same input.

## Knowledge Checkpoint 4 — Scientific Data Processing

**1. Why must -999 be converted into a missing value?**

Python and Pandas otherwise interpret -999 as a numerical measurement, which can distort statistical calculations and scientific conclusions.

**2. Why are western longitudes represented as negative numbers?**

Western longitudes are represented as negative values according to the geographic coordinate convention relative to the Prime Meridian.

**3. Why is it important to sort observations chronologically?**

Chronological sorting ensures that time-dependent calculations, hurricane trajectories, and scientific trends reflect the correct sequence of observations.

**4. What is the difference between knots and miles per hour?**

Knots measure nautical miles per hour, while mph measures statute miles per hour. One knot equals approximately 1.15078 mph.

**5. Why is HURDAT2 considered historical best-track data rather than a weather forecast?**

HURDAT2 reconstructs historical hurricane observations and characteristics after the events occurred rather than predicting future hurricane behavior.

## Day 1 — Experimental Observations

- Successfully configured NVIDIA NOOA using Python 3.12 and WSL2.
- Implemented deterministic hurricane data processing.
- Tested asynchronous agentic methods.
- Implemented and tested the Hurricane Data Agent using Maria (2017) and Fiona (2022).
- Observed that LLM responses can vary between executions.
- Improved agent instructions to reduce unsupported scientific claims.
- Identified the importance of distinguishing metadata limitations from dataset limitations.

### Hurricane Fiona — Verified Results

| Metric | Result |
|---|---:|
| Total observations | 61 |
| Mean wind speed | 69.18 knots |
| Maximum wind speed | 120 knots |
| Maximum wind speed | 138.09 mph |
| Minimum atmospheric pressure | 931 hPa |
| Landfall records | 6 |
| Missing wind measurements | 0 |
| Missing pressure measurements | 0 |

## Review Agent Evaluation

| Scenario | Expected behavior | Actual behavior | Passed? |
|---|---|---|---|
| Incorrect numerical claims | Identify all three errors | Detected all three errors | Yes |
| Unsupported economic impacts | Flag unsupported information | Flagged unsupported impacts and economic losses | Yes |
| Correct interpretation | Accept supported claims | Accepted the interpretation without corrections | Yes |

## Knowledge Checkpoint 5

**1. Why must the reviewer receive the original numerical metrics?**

Without numerical evidence, the Review Agent cannot verify the accuracy of the scientific interpretation or identify unsupported claims.

**2. Can an AI reviewer generate hallucinations?**

Yes. An AI reviewer can produce errors or interpretations that are not supported by the available data.

**3. What happens if both agents make the same mistake?**

Errors can propagate throughout the multi-agent system, reducing its accuracy and reliability.

**4. Why is human verification still important?**

Human verification is necessary to identify errors, prevent their propagation, and improve the accuracy and reliability of the system.

**5. Did your reviewer detect every intentional error?**

Yes. The reviewer identified all intentional numerical errors and unsupported claims. It also accepted the correct interpretation without requesting corrections.