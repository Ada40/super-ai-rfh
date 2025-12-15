"""
I-Agent 1 (LLM-Text) - Text-based AI Service Integration
Gathers textual information and high-level concepts (Fast Harmony: immediate resonance).
Integrates with LLM services (Grok, Claude, Kimi, ChatGPT) via Manus built-in LLM.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import grpc
from concurrent import futures
import harmonic_pb2
import harmonic_pb2_grpc
import time
import uuid
from llm_client import ManusLLMClient
from db_client import AgentDBClient


class InputAgentServicer(harmonic_pb2_grpc.InputAgentServicer):
    """
    Implements the Input Agent gRPC service.
    Receives task requests and orchestrates the full C-Agent pipeline.
    """
    
    def __init__(self, synthesis_host='localhost:50051', 
                 recursion_host='localhost:50052',
                 coordination_host='localhost:50053'):
        self.synthesis_host = synthesis_host
        self.recursion_host = recursion_host
        self.coordination_host = coordination_host
        
        # Initialize LLM client for AI processing
        try:
            self.llm_client = ManusLLMClient()
            print("[I-Agent LLM] LLM client initialized successfully")
        except Exception as e:
            print(f"[I-Agent LLM] Warning: LLM client initialization failed: {e}")
            self.llm_client = None
    
    def SubmitTask(self, request, context):
        """
        Submit a task and orchestrate the full agent pipeline.
        
        Args:
            request: TaskRequest message
            context: gRPC context
            
        Returns:
            TaskResponse message
        """
        task_id = str(uuid.uuid4())[:10]
        print(f"\n[I-Agent LLM] New task received: {task_id}")
        print(f"[I-Agent LLM] Type: {request.task_type}")
        print(f"[I-Agent LLM] Description: {request.task_description[:100]}...")
        
        try:
            # Step 1: Process with LLM if available
            ai_response = None
            if self.llm_client:
                try:
                    print(f"[I-Agent LLM] Invoking LLM for task type: {request.task_type}")
                    
                    # Generate AI response based on task type
                    if request.task_type == "text_generation":
                        ai_response = self.llm_client.generate_text(
                            prompt=request.task_description,
                            system_prompt="You are a helpful AI assistant. Provide clear, concise, and accurate responses."
                        )
                    elif request.task_type == "code_generation":
                        ai_response = self.llm_client.generate_text(
                            prompt=request.task_description,
                            system_prompt="You are an expert programmer. Generate clean, efficient, well-documented code."
                        )
                    elif request.task_type == "analysis":
                        ai_response = self.llm_client.analyze_text(
                            text=request.task_description,
                            analysis_type="general"
                        )
                    else:
                        ai_response = self.llm_client.generate_text(
                            prompt=request.task_description
                        )
                    
                    print(f"[I-Agent LLM] AI response generated ({len(ai_response)} chars)")
                except Exception as e:
                    print(f"[I-Agent LLM] LLM invocation failed: {e}")
                    ai_response = None
            
            # Step 2: Create raw input (use AI response if available, otherwise original description)
            content_for_harmonic = ai_response if ai_response else request.task_description
            
            raw_input = harmonic_pb2.RawInput(
                task_id=task_id,
                content=content_for_harmonic,
                input_type="text",
                timestamp=int(time.time() * 1000),
                source_agent="i_agent_llm_text"
            )
            
            # Step 3: Send to C-Agent 1 (Synthesis)
            print(f"[I-Agent LLM] Sending to Synthesis Agent...")
            with grpc.insecure_channel(self.synthesis_host) as channel:
                stub = harmonic_pb2_grpc.SynthesisAgentStub(channel)
                hds = stub.ProcessRawInput(raw_input)
            
            print(f"[I-Agent LLM] Received HDS from Synthesis")
            
            # Step 4: Send HDS to C-Agent 2 (Recursion)
            print(f"[I-Agent LLM] Sending to Recursion Agent...")
            with grpc.insecure_channel(self.recursion_host) as channel:
                stub = harmonic_pb2_grpc.RecursionAgentStub(channel)
                resonance_state = stub.ApplyRecursiveLogic(hds)
            
            print(f"[I-Agent LLM] Received Resonance State from Recursion")
            
            # Step 5: Send resonance state to C-Agent 3 (Coordination)
            print(f"[I-Agent LLM] Sending to Coordination Agent...")
            with grpc.insecure_channel(self.coordination_host) as channel:
                stub = harmonic_pb2_grpc.CoordinationAgentStub(channel)
                task_output = stub.FormulateOutput(resonance_state)
            
            print(f"[I-Agent LLM] Received final output from Coordination")
            print(f"[I-Agent LLM] Status: {task_output.status}")
            
            # Return response
            return harmonic_pb2.TaskResponse(
                task_id=task_id,
                status=task_output.status,
                message=task_output.message
            )
            
        except grpc.RpcError as e:
            error_msg = f"gRPC Error: {e.code()}: {e.details()}"
            print(f"[I-Agent LLM] Error: {error_msg}")
            return harmonic_pb2.TaskResponse(
                task_id=task_id,
                status="error",
                message=error_msg
            )
        except Exception as e:
            error_msg = f"Error processing task: {str(e)}"
            print(f"[I-Agent LLM] Error: {error_msg}")
            return harmonic_pb2.TaskResponse(
                task_id=task_id,
                status="error",
                message=error_msg
            )


def serve(port=50054):
    """Start the Input Agent gRPC server."""
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    harmonic_pb2_grpc.add_InputAgentServicer_to_server(
        InputAgentServicer(), server
    )
    server.add_insecure_port(f'[::]:{port}')
    server.start()
    print(f"[I-Agent LLM] Server started on port {port}")
    
    # Register agent in database
    try:
        db_client = AgentDBClient()
        db_client.register_agent(
            agent_name="I-Agent 1 (LLM-Text)",
            agent_type="i-agent",
            port=port,
            metadata='{"role": "llm_text_processing", "layer": "perception"}'
        )
    except Exception as e:
        print(f"[I-Agent LLM] Failed to register in database: {e}")
    
    server.wait_for_termination()


if __name__ == '__main__':
    serve()
