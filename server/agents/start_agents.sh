#!/bin/bash
# Start all RFH agents

# Activate virtual environment
cd /home/ubuntu/super_ai_rfh
source venv/bin/activate

# Start C-Agents
echo "Starting C-Agent 1 (Synthesis)..."
python server/agents/c_agent_synthesis.py &
SYNTHESIS_PID=$!

sleep 2

echo "Starting C-Agent 2 (Recursion)..."
python server/agents/c_agent_recursion.py &
RECURSION_PID=$!

sleep 2

echo "Starting C-Agent 3 (Coordination)..."
python server/agents/c_agent_coordination.py &
COORDINATION_PID=$!

sleep 2

echo "Starting I-Agent 1 (LLM-Text)..."
python server/agents/i_agent_llm_text.py &
INPUT_PID=$!

echo ""
echo "All agents started!"
echo "Synthesis PID: $SYNTHESIS_PID"
echo "Recursion PID: $RECURSION_PID"
echo "Coordination PID: $COORDINATION_PID"
echo "Input Agent PID: $INPUT_PID"
echo ""
echo "To stop all agents, run: kill $SYNTHESIS_PID $RECURSION_PID $COORDINATION_PID $INPUT_PID"

# Wait for all processes
wait
