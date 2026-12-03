
# NEXORA AI

### Explainable, Rule-Based Offline Virtual Assistant

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-453%20Passed-brightgreen)
![Dependencies](https://img.shields.io/badge/Dependencies-Zero-blue)
![Security](https://img.shields.io/badge/Security-Audit%20Passed-green)
![Mode](https://img.shields.io/badge/Mode-Offline-orange)

## Overview

NEXORA AI is an explainable, rule-based virtual assistant developed entirely using Python's standard library. It combines hybrid intent recognition, contextual intelligence, personalized recommendations, interactive utilities, and educational neural computation within a modular software architecture.

The system demonstrates fundamental Artificial Intelligence (AI), Machine Learning (ML), and Deep Learning (DL) concepts without relying on external APIs, trained models, internet connectivity, or third-party runtime libraries.

NEXORA emphasizes explainability, privacy-conscious processing, defensive programming, and software reliability.

---

## Key Features

| Category | Features |
|---|---|
| Intelligent Command Processing | Hybrid intent recognition, weighted rule scoring, ambiguity resolution, typo correction, and negation handling |
| Contextual Intelligence | Session memory, contextual arithmetic, conversational follow-ups, preference tracking, and session analytics |
| Core Utilities | Personalized greetings, date and time, and validated arithmetic calculations |
| Entertainment | Motivational quotes, jokes, interesting facts, and multi-level guessing games |
| AI and ML Laboratory | Activity recommendations, sentiment classification, feature extraction, and decision trees |
| Deep Learning Laboratory | Perceptrons, activation functions, neural logic gates, and multilayer neural computation |
| Explainability | Intent-matching explanations, recommendation reasoning, and mathematical computation traces |
| Security | Input validation, restricted arithmetic parsing, numerical limits, and static security analysis |
| System Management | Searchable help, application diagnostics, and runtime information |

---

## System Architecture

NEXORA follows a modular, single-process architecture that separates command processing, contextual intelligence, feature execution, and response generation.

```mermaid
flowchart TD
    A[User Input] --> B[Input Validation]
    B --> C[Text Normalization]
    C --> D[Hybrid Intent Recognition]
    D --> E[Contextual Intelligence]
    E <--> F[Session Memory]
    E --> G[Command Router]

    G --> H[Core Utilities]
    G --> I[Entertainment]
    G --> J[AI and ML Laboratory]
    G --> K[Deep Learning Laboratory]
    G --> L[System Management]

    H --> M[Response Generation]
    I --> M
    J --> M
    K --> M
    L --> M

    M --> N[Terminal Output]
    N --> A
```

### Hybrid Intent Recognition

The intent engine combines three matching strategies:

| Matching Strategy | Rule Score |
|---|---:|
| Exact Matching | 100 |
| Regular Expression Matching | 90 |
| Keyword Matching | 60–80 |

Candidate intents are ranked using predefined rule scores. Ambiguous commands trigger clarification, while potential typing errors generate suggestions that require user confirmation.

These scores represent rule-matching strength, not statistical prediction probabilities.

### Contextual Intelligence

NEXORA maintains temporary session information, including:

- User identity and personalization.
- Previous calculation results.
- Previous commands and intent decisions.
- Entertainment preferences.
- Pending suggestions and clarification.
- Game state and interaction statistics.

This enables contextual interactions such as:

```text
You: calculate 25 * 4
Result: 100

You: multiply that by 2
Result: 200
```

Session information is maintained in memory and is not persisted by the application.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.10+ | Core application development |
| re | Pattern-based intent recognition |
| difflib | Typographical error suggestions |
| dataclasses | Structured session and response models |
| datetime | Date, time, and activity recommendations |
| random | Entertainment and guessing games |
| math | Artificial neuron computations |
| unittest | Automated software testing |
| ast | Static source-code security analysis |
| time | Performance benchmarking |
| Git | Version control |

**External runtime dependencies: None**

---

## Project Structure

```text
nexora-ai/
├── main.py
├── README.md
├── .gitignore
│
├── config/
│   ├── settings.py
│   ├── intents.py
│   ├── content_data.py
│   ├── ai_rules.py
│   ├── neural_rules.py
│   └── command_catalog.py
│
├── core/
│   ├── assistant.py
│   ├── intent_engine.py
│   ├── normalizer.py
│   ├── context_engine.py
│   ├── router.py
│   ├── session.py
│   ├── response.py
│   └── diagnostics.py
│
├── features/
│   ├── greetings.py
│   ├── datetime_utils.py
│   ├── calculator.py
│   ├── content.py
│   ├── game.py
│   ├── session_analytics.py
│   ├── recommendation.py
│   ├── classifier.py
│   ├── decision_tree.py
│   ├── ai_concepts.py
│   ├── activation.py
│   ├── perceptron.py
│   ├── neural_network.py
│   ├── help_system.py
│   └── system_info.py
│
├── utils/
│   ├── validators.py
│   └── console.py
│
├── tests/
│   └── Automated test modules
│
├── tools/
│   ├── security_audit.py
│   └── benchmark.py
│
└── docs/
    ├── ARCHITECTURE.md
    ├── SECURITY.md
    └── TESTING.md
```

Package initialization files are omitted from this diagram for readability.

---

## Getting Started

### Prerequisites

- Python 3.10 or later.
- Git (optional, for cloning the repository).
- A terminal or command prompt.

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/nexora-ai.git
cd nexora-ai
```

**2. Create a virtual environment (optional)**

```bash
python -m venv .venv
```

**3. Activate the virtual environment**

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

**4. Run the application**

```bash
python main.py
```

No additional package installation is required.

---

## Usage

Enter your name when prompted and interact with NEXORA using supported natural-language command patterns.

Type `help` to explore the available commands.

### Core Utilities

| Command | Description |
|---|---|
| `hello` | Display a personalized greeting |
| `date` | Display the current date |
| `time` | Display the current time |
| `calculate 25 * 4` | Perform arithmetic |
| `multiply that by 2` | Perform contextual arithmetic |
| `what is my name` | Retrieve the session user name |

### Entertainment

| Command | Description |
|---|---|
| `quote` | Display a motivational quote |
| `joke` | Display a random joke |
| `fact` | Display an interesting fact |
| `another one` | Continue the previous content category |
| `play easy` | Start an easy guessing game |
| `play medium` | Start a medium guessing game |
| `play hard` | Start a hard guessing game |
| `game stats` | Display game statistics |

### AI and ML Laboratory

| Command | Description |
|---|---|
| `recommend` | Generate a time-based recommendation |
| `personalized recommendation` | Recommend activities using session preferences |
| `classify I love learning` | Perform rule-based sentiment classification |
| `decision tree 6 8` | Evaluate an activity decision tree |
| `ai concepts` | Explore educational AI concepts |
| `learn machine learning` | Learn about machine learning |
| `explain` | Explain the previous decision |

### Deep Learning Laboratory

| Command | Description |
|---|---|
| `perceptron 2 1 3` | Evaluate an artificial neuron |
| `neuron step 2 1 3` | Apply step activation |
| `neuron sigmoid 2 1 3` | Apply sigmoid activation |
| `neuron relu -2 1 3` | Apply ReLU activation |
| `logic and 1 0` | Evaluate an AND gate |
| `logic xor 1 0` | Evaluate XOR computation |
| `network 1 1` | Demonstrate multilayer neural computation |

### System Commands

| Command | Description |
|---|---|
| `help` | Display available commands |
| `help calculator` | Search command documentation |
| `session stats` | Display session analytics |
| `clear context` | Clear conversational context |
| `diagnostics` | Run application diagnostics |
| `version` | Display application version |
| `exit` | Terminate the session gracefully |

---

## Artificial Intelligence Demonstrations

### Rule-Based Classification

The sentiment classifier extracts textual features and assigns predefined positive or negative weights to recognized words.

The combined score determines whether the input is classified as positive, negative, or neutral.

### Decision Tree

The decision-tree module evaluates energy and workload ratings using predefined decision rules to recommend an appropriate activity.

### Artificial Neuron

The perceptron module demonstrates the fundamental computation of an artificial neuron:

$$
z = \sum_{i=1}^{n} x_i w_i + b
$$

$$
y = f(z)
$$

Where:

- `x` represents input features.
- `w` represents predefined weights.
- `b` represents bias.
- `f` represents the activation function.
- `y` represents the neuron output.

Supported activation functions:

- Step
- Sigmoid
- ReLU

The multilayer neural computation module also demonstrates XOR using a fixed-weight 2–2–1 neural architecture.

```mermaid
flowchart LR
    X1((Input 1)) --> H1((OR))
    X2((Input 2)) --> H1
    X1 --> H2((NAND))
    X2 --> H2
    H1 --> O((AND))
    H2 --> O
    O --> Y[XOR Output]
```

All neural parameters are manually configured for educational purposes. No model training or backpropagation is performed.

---

## Security Implementation

NEXORA incorporates defensive programming practices to reduce common application security risks.

| Security Control | Implementation |
|---|---|
| Input Validation | Command type, length, and character validation |
| Code Injection Prevention | Restricted arithmetic parser without eval or exec |
| Numerical Safety | Finite-number checks and bounded numerical inputs |
| Terminal Safety | Rejection of nonprintable control characters |
| Controlled Execution | Explicit command and operation registries |
| Session Integrity | Validated state updates and bounded command history |
| Privacy | Offline execution and temporary in-memory session data |
| Static Analysis | AST-based detection of configured unsafe code patterns |

The security assessment includes threat modeling, boundary value analysis, malicious-input testing, fuzz testing, and static source-code inspection.

---

## Testing and Validation

The application was developed using incremental automated testing and regression validation.

### Verified Test Results

| Metric | Result |
|---|---:|
| Total Automated Tests | 453 |
| Passed Tests | 453 |
| Failed Tests | 0 |
| Test Pass Rate | 100% |
| Regression Execution Time | 0.459 seconds |
| Generated Fuzz Inputs | 825 |
| Functional Requirements Mapped | 14/14 |
| Configured Static Security Findings | 0 |
| Static Security Audit | PASS |

### Testing Methodologies

- Unit testing
- Integration testing
- End-to-end testing
- Functional acceptance testing
- Security testing
- Boundary value analysis
- Randomized fuzz testing
- Static security analysis
- Performance benchmarking

### Run Automated Tests

```bash
python -m unittest discover -s tests -v
```

### Run Static Security Audit

```bash
python -m tools.security_audit
```

### Run Performance Benchmark

```bash
python -m tools.benchmark
```

---

## Performance Evaluation

NEXORA was benchmarked across 14 command categories using 1,000 measured executions per command.

| Performance Metric | Measured Result |
|---|---:|
| Benchmarked Commands | 14 |
| Total Measured Executions | 14,000 |
| Mean Command Latency | 0.1541 ms |
| Worst Command P95 Latency | 0.5427 ms |
| Maximum Observed Latency | 35.4047 ms |
| P95 Performance Target | 100 ms |
| Commands Meeting Target | 14/14 |
| Overall Performance Status | PASS |

These results were recorded during local validation of version 0.10.0.

Performance measurements exclude application startup, user typing time, and terminal rendering. Results may vary depending on hardware and execution environment.

---

## Project Highlights

- Modular and maintainable software architecture.
- Hybrid rule-based intent recognition.
- Context-aware conversational interactions.
- Explainable AI and neural computation demonstrations.
- Zero external runtime dependencies.
- 453 successfully executed automated tests.
- 825 generated fuzz-testing inputs.
- Zero configured static security violations.
- Sub-millisecond mean command-processing latency in local benchmarks.

---

## Limitations

- Supports predefined command patterns rather than unrestricted natural-language understanding.
- Uses manually configured rules instead of trained machine learning models.
- Session information is not persisted across application restarts.
- Operates through a text-based terminal interface.
- Does not support voice recognition or external service integration.
- Rule-based sentiment classification may not correctly interpret sarcasm, negation, or complex linguistic context.
- Successful security testing does not guarantee the absence of all vulnerabilities.

---

## Future Enhancements

Potential extensions beyond the current internship project scope include:

- Expanded natural-language command recognition.
- Multilingual interaction support.
- Configurable recommendation rules.
- Improved contextual reasoning.
- Enhanced accessibility features.
- Optional local language-model integration.

---

## Documentation

Additional technical documentation is available in the `docs` directory:

- [System Architecture](docs/ARCHITECTURE.md)
- [Security Assessment](docs/SECURITY.md)
- [Software Testing Report](docs/TESTING.md)

---

## Internship Project

| Details | Information |
|---|---|
| Organization | Nexbridge Technologies |
| Program | AI Internship Program |
| Project | Virtual AI Assistant |
| Application | NEXORA AI |
| Domain | Artificial Intelligence and Software Engineering |
| Development Approach | Modular, rule-based, offline-first |

---

## Author

**Padalinga Praveen T**

B.E. Computer Science and Engineering (Cyber Security)

Sri Krishna College of Technology, Coimbatore, India.

Interests: Artificial Intelligence, Cybersecurity, Software Engineering, and Problem Solving.

---

<p align="center">
  <b>NEXORA AI</b><br>
  Intelligent Interaction. Explainable Decisions. Secure Engineering.
</p>
