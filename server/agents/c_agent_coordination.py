"""
C-Agent 3 (Coordination) - Action Formulation & Output
Validates the final state from C-Agent 2 and formats the output for the Action Layer.
Ensures "Harmonic Coherence Achieved" before releasing results.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import grpc
from concurrent import futures
import harmonic_pb2
import harmonic_pb2_grpc
import time
from db_client import AgentDBClient


class CoordinationAgentServicer(harmonic_pb2_grpc.CoordinationAgentServicer):
    """
    Implements the Coordination Agent gRPC service.
    Validates resonance state and formulates final output.
    """
    
    def __init__(self):
        self.coherence_threshold = 0.05  # Minimum resonance for coherence
    
    def FormulateOutput(self, request, context):
        """
        Formulate final output from resonance state.
        
        Args:
            request: ResonanceState message
            context: gRPC context
            
        Returns:
            TaskOutput message
        """
        print(f"[Coordination] Processing resonance state for task {request.task_id}")
        print(f"[Coordination] Resonance: {request.resonance_score:.3f}, Depth: {request.recursion_depth}, Stable: {request.is_stable}")
        
        # Validate harmonic coherence
        is_coherent = self._validate_coherence(request)
        
        # Formulate output based on coherence
        if is_coherent:
            status = "success"
            message = self._create_success_message(request)
            output_data = self._format_output_data(request)
        else:
            status = "error"
            message = self._create_error_message(request)
            output_data = ""
        
        # Create task output
        task_output = harmonic_pb2.TaskOutput(
            task_id=request.task_id,
            status=status,
            final_state_value=request.current_state,
            message=message,
            output_data=output_data,
            timestamp=int(time.time() * 1000)
        )
        
        print(f"[Coordination] Output status: {status}")
        print(f"[Coordination] Message: {message}")
        
        return task_output
    
    def _validate_coherence(self, resonance_state):
        """
        Validate if the system has achieved harmonic coherence.
        
        Args:
            resonance_state: ResonanceState message
            
        Returns:
            Boolean indicating coherence
        """
        # Check resonance threshold
        if resonance_state.resonance_score < self.coherence_threshold:
            print(f"[Coordination] Coherence failed: Resonance {resonance_state.resonance_score:.3f} < {self.coherence_threshold}")
            return False
        
        # Check stability
        if not resonance_state.is_stable:
            print(f"[Coordination] Coherence failed: System not stable")
            return False
        
        # Check recursion depth (too shallow might indicate incomplete processing)
        if resonance_state.recursion_depth < 2:
            print(f"[Coordination] Coherence warning: Shallow recursion depth {resonance_state.recursion_depth}")
            # Don't fail, but note it
        
        print(f"[Coordination] Harmonic Coherence Achieved!")
        return True
    
    def _create_success_message(self, resonance_state):
        """Create success message with coherence details."""
        return (
            f"Harmonic Coherence Achieved! "
            f"The system has processed the information and reached a stable harmonic state. "
            f"Resonance Score: {resonance_state.resonance_score:.3f}, "
            f"Recursion Depth: {resonance_state.recursion_depth}, "
            f"Final State: {resonance_state.current_state:.3f}. "
            f"Ready to execute task."
        )
    
    def _create_error_message(self, resonance_state):
        """Create error message explaining coherence failure."""
        reasons = []
        
        if resonance_state.resonance_score < self.coherence_threshold:
            reasons.append(f"Low resonance score ({resonance_state.resonance_score:.3f} < {self.coherence_threshold})")
        
        if not resonance_state.is_stable:
            reasons.append("System did not stabilize")
        
        reason_str = ", ".join(reasons) if reasons else "Unknown reason"
        
        return (
            f"Harmonic Coherence Failed. "
            f"The system could not achieve a stable harmonic state. "
            f"Reason: {reason_str}. "
            f"Please reformulate the task or provide additional context."
        )
    
    def _format_output_data(self, resonance_state):
        """Format output data for downstream action modules."""
        # This would contain the actual task result
        # For now, return a structured summary
        return (
            f"{{\"resonance\": {resonance_state.resonance_score:.3f}, "
            f"\"depth\": {resonance_state.recursion_depth}, "
            f"\"state\": {resonance_state.current_state:.3f}, "
            f"\"stable\": {str(resonance_state.is_stable).lower()}}}"
        )


def serve(port=50053):
    """Start the Coordination Agent gRPC server."""
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    harmonic_pb2_grpc.add_CoordinationAgentServicer_to_server(
        CoordinationAgentServicer(), server
    )
    server.add_insecure_port(f'[::]:{port}')
    server.start()
    print(f"[Coordination Agent] Server started on port {port}")
    
    # Register agent in database
    try:
        db_client = AgentDBClient()
        db_client.register_agent(
            agent_name="C-Agent 3 (Coordination)",
            agent_type="c-agent",
            port=port,
            metadata='{"role": "output_coordination", "layer": "cognition"}'
        )
    except Exception as e:
        print(f"[Coordination Agent] Failed to register in database: {e}")
    
    server.wait_for_termination()


if __name__ == '__main__':
    serve()
