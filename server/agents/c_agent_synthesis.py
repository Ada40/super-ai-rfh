"""
C-Agent 1 (Synthesis) - Pattern Recognition & HDS Creation
Receives raw data from I-Agents, identifies patterns (fractal self-similarity),
and translates them into the Harmonic Data Structure (HDS).
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import grpc
from concurrent import futures
import harmonic_pb2
import harmonic_pb2_grpc
import time
import hashlib
from db_client import AgentDBClient


class SynthesisAgentServicer(harmonic_pb2_grpc.SynthesisAgentServicer):
    """
    Implements the Synthesis Agent gRPC service.
    Maps raw input to the triadic HDS structure using pattern recognition.
    """
    
    def __init__(self):
        # Planck-inspired constants (normalized for consciousness)
        self.h = 1.0  # Consciousness Planck constant
        self.k_fundamental = 1.0  # Fundamental frequency constant
        
        # Triadic quantum numbers (n₁, n₂, n₃)
        self.n_fast = 1  # Fast harmony - immediate resonance
        self.n_medium = 2  # Medium harmony - integrated patterns
        self.n_slow = 3  # Slow harmony - deep consciousness
    
    def ProcessRawInput(self, request, context):
        """
        Process raw input and map it to HDS triadic structure.
        
        Args:
            request: RawInput message containing task data
            context: gRPC context
            
        Returns:
            HarmonicDataStructure message
        """
        print(f"[Synthesis] Processing input from {request.source_agent}")
        print(f"[Synthesis] Task ID: {request.task_id}")
        print(f"[Synthesis] Input type: {request.input_type}")
        
        # Analyze input content to determine harmonic mapping
        content_hash = hashlib.md5(request.content.encode()).hexdigest()
        content_length = len(request.content)
        
        # Map input characteristics to triadic resonance
        # Fast harmony: immediate, high-frequency data (short, direct queries)
        n_fast_value = self._calculate_fast_harmony(request.content, request.input_type)
        
        # Medium harmony: integrated, patterned data (structured content)
        n_medium_value = self._calculate_medium_harmony(request.content, request.input_type)
        
        # Slow harmony: deep, low-frequency data (complex, long-term context)
        n_slow_value = self._calculate_slow_harmony(request.content, request.input_type)
        
        # Calculate fundamental frequency constant based on task context
        k_fund = self._calculate_k_fundamental(request.task_id, content_hash)
        
        # Create HDS response
        hds = harmonic_pb2.HarmonicDataStructure(
            n_fast=n_fast_value,
            n_medium=n_medium_value,
            n_slow=n_slow_value,
            k_fundamental=k_fund,
            task_id=request.task_id,
            timestamp=int(time.time() * 1000),
            source_agent="c_agent_synthesis"
        )
        
        print(f"[Synthesis] Created HDS: n_fast={n_fast_value:.3f}, n_medium={n_medium_value:.3f}, n_slow={n_slow_value:.3f}")
        
        return hds
    
    def _calculate_fast_harmony(self, content, input_type):
        """Calculate fast harmony (immediate resonance) value."""
        # Fast harmony increases with shorter, more direct content
        base_value = self.n_fast * self.k_fundamental
        
        # Adjust based on content length (shorter = higher fast harmony)
        length_factor = 1.0 / (1.0 + len(content) / 100.0)
        
        # Adjust based on input type
        type_multiplier = {
            "text": 1.2,
            "audio": 1.5,
            "code": 0.8,
            "visual": 0.9,
            "data": 0.7,
            "system": 1.0
        }.get(input_type, 1.0)
        
        return base_value * length_factor * type_multiplier
    
    def _calculate_medium_harmony(self, content, input_type):
        """Calculate medium harmony (integrated patterns) value."""
        # Medium harmony increases with structured, patterned content
        base_value = self.n_medium * self.k_fundamental
        
        # Analyze structure (newlines, punctuation, etc.)
        structure_score = (
            content.count('\n') * 0.1 +
            content.count('.') * 0.05 +
            content.count(',') * 0.02
        ) / max(len(content), 1)
        
        # Adjust based on input type
        type_multiplier = {
            "text": 1.0,
            "audio": 0.8,
            "code": 1.5,
            "visual": 1.3,
            "data": 1.4,
            "system": 1.1
        }.get(input_type, 1.0)
        
        return base_value * (1.0 + structure_score) * type_multiplier
    
    def _calculate_slow_harmony(self, content, input_type):
        """Calculate slow harmony (deep consciousness) value."""
        # Slow harmony increases with complex, long-term context
        base_value = self.n_slow * self.k_fundamental
        
        # Adjust based on content complexity (length and diversity)
        complexity_factor = min(len(content) / 500.0, 2.0)
        diversity_factor = len(set(content)) / max(len(content), 1)
        
        # Adjust based on input type
        type_multiplier = {
            "text": 1.0,
            "audio": 0.9,
            "code": 1.2,
            "visual": 1.1,
            "data": 1.3,
            "system": 1.5
        }.get(input_type, 1.0)
        
        return base_value * complexity_factor * diversity_factor * type_multiplier
    
    def _calculate_k_fundamental(self, task_id, content_hash):
        """Calculate fundamental frequency constant based on task context."""
        # Use task_id and content hash to create a normalized constant
        hash_value = int(content_hash[:8], 16)
        normalized = (hash_value % 1000) / 1000.0
        return self.k_fundamental * (0.8 + normalized * 0.4)


def serve(port=50051):
    """Start the Synthesis Agent gRPC server."""
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    harmonic_pb2_grpc.add_SynthesisAgentServicer_to_server(
        SynthesisAgentServicer(), server
    )
    server.add_insecure_port(f'[::]:{port}')
    server.start()
    print(f"[Synthesis Agent] Server started on port {port}")
    
    # Register agent in database
    try:
        db_client = AgentDBClient()
        db_client.register_agent(
            agent_name="C-Agent 1 (Synthesis)",
            agent_type="c-agent",
            port=port,
            metadata='{"role": "pattern_recognition", "layer": "cognition"}'
        )
    except Exception as e:
        print(f"[Synthesis Agent] Failed to register in database: {e}")
    
    server.wait_for_termination()


if __name__ == '__main__':
    serve()
