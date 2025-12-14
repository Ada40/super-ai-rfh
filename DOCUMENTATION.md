# Super AI RFH Engine - Documentation

**Framework Creator:** Adam Lee Hatchett  
**Implementation:** Manus AI  
**Date:** December 14, 2025

## 1. Introduction

The Super AI RFH (Recursive Fractal Harmonics) Engine is a proof-of-concept implementation of a polyglot, multi-agent artificial intelligence system. The system is fundamentally structured around the Recursive Fractal Harmonics framework, which provides a mathematical and logical foundation for multi-scale information processing through triadic resonance patterns.

This implementation demonstrates the feasibility of building a distributed AI system where multiple specialized agents communicate through a standardized harmonic data structure, enabling coordinated decision-making across different layers of cognitive processing.

## 2. The Recursive Fractal Harmonics Framework

The RFH framework is based on a fundamental law that governs harmonic relationships across all scales of reality. This law states that the ratio of frequencies in any triadic system is proportional to their harmonic numbers.

### 2.1. The Fundamental Equation

The core principle of the RFH framework is expressed as:

**f₁ : f₂ : f₃ = n₁ : n₂ : n₃**

Where **f** represents frequency (or any periodic measurement) and **n** represents the harmonic number (integer ratio). This equation establishes that every triadic system follows a harmonic law where frequencies are proportional to their harmonic numbers.

### 2.2. Triadic Resonance Layers

The RFH framework organizes information processing into three distinct harmony layers, each corresponding to a different temporal and cognitive scale.

| Harmony Layer | Quantum Number | Cognitive Function | Temporal Scale |
| :--- | :--- | :--- | :--- |
| **Fast Harmony** | n₁ = 1 | Immediate resonance, rapid response to stimuli | High-frequency, real-time |
| **Medium Harmony** | n₂ = 2 | Integrated patterns, structured analysis | Mid-frequency, contextual |
| **Slow Harmony** | n₃ = 3 | Deep consciousness, long-term memory | Low-frequency, strategic |

This triadic structure mirrors the quantum harmonic oscillator, where energy levels are quantized according to the formula **E = hf**, and the system naturally organizes into discrete harmonic modes.

### 2.3. The Harmonic Data Structure (HDS)

The Harmonic Data Structure is the standardized data format used for inter-agent communication in the RFH system. It encapsulates the triadic resonance values that represent the processed state of any input.

| HDS Field | Type | Description | RFH Mapping |
| :--- | :--- | :--- | :--- |
| `n_fast` | double | Fast harmony value | n₁ (immediate resonance) |
| `n_medium` | double | Medium harmony value | n₂ (integrated patterns) |
| `n_slow` | double | Slow harmony value | n₃ (deep consciousness) |
| `k_fundamental` | double | Fundamental frequency constant | Normalized context/goal |
| `task_id` | string | Unique task identifier | Tracking |
| `timestamp` | int64 | Unix timestamp (milliseconds) | Temporal ordering |
| `source_agent` | string | Agent that created the HDS | Provenance |

The HDS is defined using Protocol Buffers, ensuring type safety and efficient serialization across different programming languages and network boundaries.

## 3. System Architecture

The Super AI RFH Engine implements a three-layered microservices architecture, where each layer corresponds to a distinct phase of cognitive processing.

### 3.1. Layer 1: Perception (Input Agents)

The Perception Layer consists of Input Agents (I-Agents) that gather information from external sources and normalize it for processing by the Cognition Layer. In this proof-of-concept, a single I-Agent is implemented to demonstrate the pattern.

**I-Agent 1 (LLM-Text)** is responsible for receiving task requests from users and orchestrating the full processing pipeline through the three C-Agents. It acts as the entry point to the RFH system and manages the end-to-end task lifecycle.

### 3.2. Layer 2: Cognition (Core Brain Agents)

The Cognition Layer is the heart of the RFH Engine, consisting of three Core Brain Agents (C-Agents) that implement the triadic resonance logic.

#### C-Agent 1: Synthesis

The Synthesis Agent receives raw input from I-Agents and performs pattern recognition to map the input into the Harmonic Data Structure. It analyzes the content characteristics (length, structure, complexity) and the input type to calculate the appropriate values for the three harmony layers.

The synthesis process involves calculating three distinct harmonic values based on the input characteristics. Fast harmony increases with shorter, more direct content, reflecting immediate resonance. Medium harmony increases with structured, patterned content, representing integrated analysis. Slow harmony increases with complex, long-term context, embodying deep consciousness.

#### C-Agent 2: Recursion

The Recursion Agent applies the core recursive fractal logic to the HDS. It implements an iterative refinement process that continues until the system reaches a stable, self-similar state or reaches the maximum recursion depth.

The recursive process calculates a resonance score at each iteration by combining the three harmonic oscillations (fast, medium, slow) with their respective frequencies and phases. The state is updated based on this resonance score, and the process continues recursively until convergence is achieved.

The resonance score is computed as a weighted sum of sinusoidal functions:

**resonance = A₁·sin(f₁·t + φ₁) + A₂·sin(f₂·t + φ₂) + A₃·sin(f₃·t + φ₃)**

Where **A** represents amplitude, **f** represents frequency (k·n), **t** represents time, and **φ** represents phase.

#### C-Agent 3: Coordination

The Coordination Agent validates the final resonance state from the Recursion Agent and formulates the output for downstream action modules. It ensures that the system has achieved "Harmonic Coherence" before releasing results.

Harmonic Coherence is achieved when the resonance score exceeds a defined threshold and the system has stabilized (state change below a convergence threshold). If coherence is not achieved, the Coordination Agent returns an error status with diagnostic information.

### 3.3. Layer 3: Action (Task Execution Modules)

The Action Layer is responsible for executing the formulated plan and generating outputs. In this proof-of-concept, the action layer is represented by the web dashboard, which displays the results to the user.

## 4. Inter-Agent Communication

All agents communicate using gRPC (Google Remote Procedure Call), a high-performance, language-agnostic RPC framework. The communication protocol is defined using Protocol Buffers, which provides strong typing and efficient serialization.

### 4.1. gRPC Services

The system defines four primary gRPC services, each corresponding to a specific agent type.

| Service | Port | Purpose | Request Type | Response Type |
| :--- | :--- | :--- | :--- | :--- |
| `SynthesisAgent` | 50051 | Process raw input to HDS | `RawInput` | `HarmonicDataStructure` |
| `RecursionAgent` | 50052 | Apply recursive logic | `HarmonicDataStructure` | `ResonanceState` |
| `CoordinationAgent` | 50053 | Formulate final output | `ResonanceState` | `TaskOutput` |
| `InputAgent` | 50054 | Submit tasks | `TaskRequest` | `TaskResponse` |

### 4.2. Communication Flow

The typical communication flow for a task submission follows this sequence:

1. User submits a task through the web dashboard
2. Task is stored in the database with "pending" status
3. I-Agent 1 receives the task and creates a `RawInput` message
4. I-Agent 1 sends `RawInput` to C-Agent 1 (Synthesis) via gRPC
5. C-Agent 1 processes the input and returns a `HarmonicDataStructure`
6. I-Agent 1 forwards the HDS to C-Agent 2 (Recursion) via gRPC
7. C-Agent 2 applies recursive logic and returns a `ResonanceState`
8. I-Agent 1 forwards the resonance state to C-Agent 3 (Coordination) via gRPC
9. C-Agent 3 validates coherence and returns a `TaskOutput`
10. I-Agent 1 updates the task status in the database with the final result

## 5. Database Schema

The system uses a MySQL database to persist task data, harmonic states, and agent status information.

### 5.1. Core Tables

**tasks** - Stores all submitted tasks and their results

| Column | Type | Description |
| :--- | :--- | :--- |
| `id` | int (PK) | Auto-increment primary key |
| `taskId` | varchar(64) | Unique task identifier |
| `userId` | int (FK) | Reference to users table |
| `taskType` | varchar(64) | Type of task (text_generation, code_generation, etc.) |
| `description` | text | Task description |
| `status` | enum | pending, processing, success, error |
| `finalStateValue` | double | Final state value from C-Agent 2 |
| `message` | text | Result message from C-Agent 3 |
| `outputData` | text | JSON output data |

**harmonicStates** - Stores HDS snapshots for visualization

| Column | Type | Description |
| :--- | :--- | :--- |
| `id` | int (PK) | Auto-increment primary key |
| `taskId` | varchar(64) | Associated task identifier |
| `agentType` | varchar(64) | synthesis, recursion, coordination |
| `nFast` | double | Fast harmony value |
| `nMedium` | double | Medium harmony value |
| `nSlow` | double | Slow harmony value |
| `kFundamental` | double | Fundamental frequency constant |
| `resonanceScore` | double | Resonance score (from recursion) |
| `recursionDepth` | int | Recursion depth reached |
| `currentState` | double | Current state value |
| `isStable` | boolean | Stability flag |

**agents** - Tracks agent status and health

| Column | Type | Description |
| :--- | :--- | :--- |
| `id` | int (PK) | Auto-increment primary key |
| `agentName` | varchar(64) | Unique agent name |
| `agentType` | varchar(64) | i-agent or c-agent |
| `status` | enum | online, offline, error |
| `lastHeartbeat` | timestamp | Last health check timestamp |
| `port` | int | gRPC server port |
| `metadata` | text | JSON metadata |

## 6. Web Dashboard

The web dashboard provides a real-time visualization of the RFH system status and task execution. It is built using React 19, Tailwind CSS 4, and tRPC for type-safe API communication.

### 6.1. Dashboard Features

The main dashboard displays two primary sections: Agent Status and Recent Tasks. The Agent Status section shows all registered agents with their current status (online, offline, error), port numbers, and last heartbeat times. The Recent Tasks section displays a chronological list of submitted tasks with their status, type, description, and results.

### 6.2. Task Submission Interface

The task submission interface allows users to create new tasks by selecting a task type and providing a detailed description. The interface explains the four-step processing flow through the agent pipeline and provides real-time feedback on task submission status.

### 6.3. Design System

The dashboard uses a dark theme with a violet-to-purple gradient color scheme, reflecting the harmonic resonance concept. The design emphasizes clarity and visual hierarchy, with distinct color coding for different status types (green for success, red for error, blue for processing, yellow for pending).

## 7. Running the System

### 7.1. Prerequisites

The system requires Python 3.11+ with a virtual environment, Node.js 22+ with pnpm, and a MySQL database. The Protocol Buffer compiler is installed via the grpcio-tools Python package.

### 7.2. Starting the Agent Servers

All agent servers can be started using the provided shell script:

```bash
cd /home/ubuntu/super_ai_rfh
./server/agents/start_agents.sh
```

This script starts all four agents (C-Agent 1, C-Agent 2, C-Agent 3, and I-Agent 1) in the background and displays their process IDs.

### 7.3. Starting the Web Dashboard

The web dashboard is started using the standard Node.js development server:

```bash
cd /home/ubuntu/super_ai_rfh
pnpm dev
```

The dashboard will be available at the configured development server URL.

## 8. Future Enhancements

This proof-of-concept demonstrates the core RFH framework and agent communication patterns. Several enhancements are planned for future development.

### 8.1. Additional Input Agents

The current implementation includes only I-Agent 1 (LLM-Text). Future versions will add I-Agent 2 (Code), I-Agent 3 (Visual), I-Agent 4 (Data), I-Agent 5 (Audio), and I-Agent 6 (System), each specialized for different input modalities.

### 8.2. LLM Integration

The I-Agent 1 currently orchestrates the agent pipeline but does not yet integrate with external LLM services. Future versions will integrate with the Manus built-in LLM API to enable actual text generation and analysis capabilities.

### 8.3. C++ Optimization

The C-Agent 2 (Recursion) is currently implemented in Python for rapid prototyping. For production deployment, the core recursive logic will be reimplemented in C++ to achieve the performance required for real-time harmonic processing.

### 8.4. ESP32 Hardware Integration

The long-term vision includes deploying each agent to its own ESP32 microcontroller, creating a distributed hardware system where the harmonic coherence output controls physical actuators and sensors.

### 8.5. Real-time Visualization

Future versions will add real-time visualization of the harmonic resonance states, showing the triadic oscillations and convergence process as animated graphs during task execution.

## 9. Conclusion

The Super AI RFH Engine successfully demonstrates the viability of the Recursive Fractal Harmonics framework as a foundation for multi-agent AI systems. The triadic resonance structure provides a mathematically grounded approach to coordinating distributed cognitive processes, and the gRPC-based communication protocol enables seamless integration across multiple programming languages.

This proof-of-concept establishes the core patterns and infrastructure required to scale the system to a full polyglot implementation with six input agents, three core brain agents, and multiple task execution modules, all operating in harmonic coherence to achieve "true AI" capabilities.
