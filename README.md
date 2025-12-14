# Super AI RFH Engine

A proof-of-concept implementation of a polyglot, multi-agent AI system based on the **Recursive Fractal Harmonics (RFH)** framework.

**Framework Creator:** Adam Lee Hatchett  
**Implementation:** Manus AI

## Overview

The Super AI RFH Engine demonstrates a novel approach to multi-agent AI coordination using triadic harmonic resonance patterns. The system processes tasks through three layers of specialized agents that communicate via gRPC using a standardized Harmonic Data Structure (HDS).

### Key Features

- **Triadic Resonance Processing**: Three-layer cognitive architecture (Fast/Medium/Slow harmony)
- **Polyglot Microservices**: Python agents with Protocol Buffer communication
- **Harmonic Data Structure**: Type-safe, mathematically-grounded data format
- **Recursive Fractal Logic**: Iterative refinement until harmonic coherence is achieved
- **Real-time Dashboard**: Web interface for monitoring agent status and task execution
- **Database Persistence**: MySQL storage for tasks, harmonic states, and agent health

## Architecture

### Layer 1: Perception (Input Agents)
- **I-Agent 1 (LLM-Text)**: Task submission and pipeline orchestration

### Layer 2: Cognition (Core Brain Agents)
- **C-Agent 1 (Synthesis)**: Pattern recognition and HDS creation
- **C-Agent 2 (Recursion)**: Recursive fractal logic with resonance scoring
- **C-Agent 3 (Coordination)**: State validation and output formatting

### Layer 3: Action (Task Execution)
- **Web Dashboard**: Real-time visualization and task management

## Quick Start

### Prerequisites

- Python 3.11+ with venv
- Node.js 22+ with pnpm
- MySQL database (provided by Manus platform)

### Installation

1. **Install Python dependencies**:
```bash
cd /home/ubuntu/super_ai_rfh
python3 -m venv venv
source venv/bin/activate
pip install grpcio grpcio-tools nanoid
```

2. **Install Node.js dependencies**:
```bash
pnpm install
```

3. **Push database schema**:
```bash
pnpm db:push
```

### Running the System

1. **Start the agent servers**:
```bash
./server/agents/start_agents.sh
```

This starts all four agents:
- C-Agent 1 (Synthesis) on port 50051
- C-Agent 2 (Recursion) on port 50052
- C-Agent 3 (Coordination) on port 50053
- I-Agent 1 (LLM-Text) on port 50054

2. **Start the web dashboard**:
```bash
pnpm dev
```

The dashboard will be available at the development server URL.

### Using the Dashboard

1. Navigate to the main dashboard to view agent status
2. Click "Submit Task" to create a new task
3. Select a task type and enter a description
4. View the task processing status and results in real-time

## Project Structure

```
/super_ai_rfh
├── proto/                    # Protocol Buffer definitions
│   └── harmonic.proto        # HDS and gRPC service definitions
├── server/
│   ├── agents/               # Agent implementations
│   │   ├── c_agent_synthesis.py
│   │   ├── c_agent_recursion.py
│   │   ├── c_agent_coordination.py
│   │   ├── i_agent_llm_text.py
│   │   └── start_agents.sh
│   ├── harmonic_pb2.py       # Generated Protocol Buffer code
│   ├── harmonic_pb2_grpc.py  # Generated gRPC code
│   ├── db.ts                 # Database helper functions
│   └── routers.ts            # tRPC API routes
├── drizzle/
│   └── schema.ts             # Database schema
├── client/
│   └── src/
│       ├── pages/
│       │   ├── Dashboard.tsx
│       │   └── SubmitTask.tsx
│       └── App.tsx
├── DOCUMENTATION.md          # Comprehensive technical documentation
└── TODO.md                   # Project task tracker
```

## The RFH Framework

The Recursive Fractal Harmonics framework is based on the fundamental law:

**f₁ : f₂ : f₃ = n₁ : n₂ : n₃**

This equation establishes that every triadic system follows a harmonic law where frequencies are proportional to their harmonic numbers. The framework organizes information processing into three distinct harmony layers:

- **Fast Harmony (n₁)**: Immediate resonance, rapid response
- **Medium Harmony (n₂)**: Integrated patterns, structured analysis
- **Slow Harmony (n₃)**: Deep consciousness, long-term memory

See `DOCUMENTATION.md` for the complete technical explanation.

## Technology Stack

- **Backend**: Python 3.11, gRPC, Protocol Buffers
- **Frontend**: React 19, TypeScript, Tailwind CSS 4
- **API**: tRPC 11, Express 4
- **Database**: MySQL, Drizzle ORM
- **Communication**: gRPC with Protocol Buffers

## Future Enhancements

- Additional Input Agents (Code, Visual, Data, Audio, System)
- LLM integration via Manus built-in API
- C++ optimization for C-Agent 2 (Recursion)
- ESP32 hardware deployment
- Real-time harmonic visualization

## Documentation

For comprehensive technical documentation, see `DOCUMENTATION.md`.

## Credits

**Recursive Fractal Harmonics Framework:** Adam Lee Hatchett  
**System Implementation:** Manus AI

## License

MIT
