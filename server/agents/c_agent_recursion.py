"""
C-Agent 2 (Recursion) - Decision & Planning
Applies the core RFH recursive logic to the HDS.
Iteratively refines the problem space until a stable, self-similar solution is found.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import grpc
from concurrent import futures
import harmonic_pb2
import harmonic_pb2_grpc
import time
import math
from db_client import AgentDBClient


class RecursionAgentServicer(harmonic_pb2_grpc.RecursionAgentServicer):
    """
    Implements the Recursion Agent gRPC service.
    Applies recursive fractal logic with resonance scoring.
    """
    
    def __init__(self):
        self.max_depth = 5  # Maximum recursion depth
        self.stability_threshold = 0.05  # Threshold for stable state
    
    def ApplyRecursiveLogic(self, request, context):
        """
        Apply recursive fractal logic to HDS.
        
        Args:
            request: HarmonicDataStructure message
            context: gRPC context
            
        Returns:
            ResonanceState message
        """
        print(f"[Recursion] Processing HDS for task {request.task_id}")
        print(f"[Recursion] Input HDS: n_fast={request.n_fast:.3f}, n_medium={request.n_medium:.3f}, n_slow={request.n_slow:.3f}")
        
        # Initialize state with HDS values
        initial_state = self._compute_initial_state(request)
        
        # Apply recursive fractal logic
        final_state, depth, is_stable = self._recursive_fractal_logic(
            request, initial_state, depth=0
        )
        
        # Calculate final resonance score
        resonance_score = self._calculate_resonance_score(request, final_state)
        
        # Create resonance state response
        resonance_state = harmonic_pb2.ResonanceState(
            task_id=request.task_id,
            resonance_score=resonance_score,
            recursion_depth=depth,
            current_state=final_state,
            is_stable=is_stable,
            timestamp=int(time.time() * 1000)
        )
        
        print(f"[Recursion] Final state: {final_state:.3f}, Resonance: {resonance_score:.3f}, Depth: {depth}, Stable: {is_stable}")
        
        return resonance_state
    
    def _compute_initial_state(self, hds):
        """Compute initial state from HDS."""
        # Weighted combination of triadic harmonics
        return (
            hds.n_fast * 0.5 +
            hds.n_medium * 0.3 +
            hds.n_slow * 0.2
        ) * hds.k_fundamental
    
    def _recursive_fractal_logic(self, hds, current_state, depth=0):
        """
        Core recursive fractal logic.
        
        Args:
            hds: HarmonicDataStructure
            current_state: Current state value
            depth: Current recursion depth
            
        Returns:
            Tuple of (final_state, depth, is_stable)
        """
        if depth >= self.max_depth:
            return current_state, depth, False
        
        # Calculate triadic resonance (Fast/Medium/Slow)
        current_time = time.time()
        
        # Frequencies (f = k * n)
        f_fast = hds.k_fundamental * hds.n_fast
        f_medium = hds.k_fundamental * hds.n_medium
        f_slow = hds.k_fundamental * hds.n_slow
        
        # Amplitudes (from HDS values)
        amplitude_fast = min(hds.n_fast / 10.0, 1.0)
        amplitude_medium = min(hds.n_medium / 10.0, 1.0)
        amplitude_slow = min(hds.n_slow / 10.0, 1.0)
        
        # Phase coherence (using depth as phase offset)
        phase_fast = depth * 0.1
        phase_medium = depth * 0.15
        phase_slow = depth * 0.2
        
        # Calculate resonance score (triadic harmonic oscillation)
        resonance_score = (
            amplitude_fast * math.sin(f_fast * current_time + phase_fast) +
            amplitude_medium * math.sin(f_medium * current_time + phase_medium) +
            amplitude_slow * math.sin(f_slow * current_time + phase_slow)
        )
        
        # Update state based on resonance (fractal self-similarity)
        new_state = current_state + (resonance_score * 0.1)
        
        # Check for stability (convergence)
        state_change = abs(new_state - current_state)
        is_stable = state_change < self.stability_threshold
        
        print(f"[Recursion] Depth {depth}: State {current_state:.3f} → {new_state:.3f}, Resonance {resonance_score:.3f}, Change {state_change:.4f}")
        
        if is_stable:
            return new_state, depth, True
        
        # Recursive call (fractal iteration)
        return self._recursive_fractal_logic(hds, new_state, depth + 1)
    
    def _calculate_resonance_score(self, hds, final_state):
        """Calculate final resonance score."""
        # Resonance is the harmonic alignment of the triadic system
        # Higher score = better alignment with the fundamental law
        
        # Calculate expected ratios (f₁:f₂:f₃ = n₁:n₂:n₃)
        ratio_12 = hds.n_fast / max(hds.n_medium, 0.001)
        ratio_23 = hds.n_medium / max(hds.n_slow, 0.001)
        ratio_13 = hds.n_fast / max(hds.n_slow, 0.001)
        
        # Ideal ratios for harmonic resonance
        ideal_ratio_12 = 0.5  # 1:2
        ideal_ratio_23 = 0.67  # 2:3
        ideal_ratio_13 = 0.33  # 1:3
        
        # Calculate deviation from ideal
        deviation = (
            abs(ratio_12 - ideal_ratio_12) +
            abs(ratio_23 - ideal_ratio_23) +
            abs(ratio_13 - ideal_ratio_13)
        ) / 3.0
        
        # Convert to resonance score (lower deviation = higher resonance)
        resonance = 1.0 / (1.0 + deviation)
        
        # Adjust by final state stability
        resonance *= (1.0 - min(abs(final_state), 1.0) * 0.2)
        
        return resonance


def serve(port=50052):
    """Start the Recursion Agent gRPC server."""
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    harmonic_pb2_grpc.add_RecursionAgentServicer_to_server(
        RecursionAgentServicer(), server
    )
    server.add_insecure_port(f'[::]:{port}')
    server.start()
    print(f"[Recursion Agent] Server started on port {port}")
    
    # Register agent in database
    try:
        db_client = AgentDBClient()
        db_client.register_agent(
            agent_name="C-Agent 2 (Recursion)",
            agent_type="c-agent",
            port=port,
            metadata='{"role": "recursive_logic", "layer": "cognition"}'
        )
    except Exception as e:
        print(f"[Recursion Agent] Failed to register in database: {e}")
    
    server.wait_for_termination()


if __name__ == '__main__':
    serve()
