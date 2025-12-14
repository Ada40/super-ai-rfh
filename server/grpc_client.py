#!/usr/bin/env python3
"""
gRPC Client Wrapper for Node.js Backend
Allows the Node.js tRPC server to invoke the Python agent pipeline.
RFH Framework by Adam Lee Hatchett
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import grpc
import harmonic_pb2
import harmonic_pb2_grpc
import json


def submit_task_to_agents(task_id, task_type, description):
    """
    Submit a task to the I-Agent pipeline and return the result.
    
    Args:
        task_id: Unique task identifier
        task_type: Type of task (text_generation, code_generation, etc.)
        description: Task description
        
    Returns:
        JSON string with status, message, and task_id
    """
    try:
        # Connect to I-Agent 1 (LLM-Text)
        channel = grpc.insecure_channel('localhost:50054')
        stub = harmonic_pb2_grpc.InputAgentStub(channel)
        
        # Create task request
        request = harmonic_pb2.TaskRequest(
            task_description=description,
            task_type=task_type
        )
        
        # Submit task
        response = stub.SubmitTask(request)
        
        # Return result as JSON
        result = {
            "task_id": response.task_id,
            "status": response.status,
            "message": response.message
        }
        
        print(json.dumps(result))
        return result
        
    except grpc.RpcError as e:
        error_result = {
            "task_id": task_id,
            "status": "error",
            "message": f"gRPC Error: {e.code()}: {e.details()}"
        }
        print(json.dumps(error_result), file=sys.stderr)
        return error_result
    except Exception as e:
        error_result = {
            "task_id": task_id,
            "status": "error",
            "message": f"Error: {str(e)}"
        }
        print(json.dumps(error_result), file=sys.stderr)
        return error_result


if __name__ == '__main__':
    # Command-line interface for testing
    if len(sys.argv) < 4:
        print("Usage: python grpc_client.py <task_id> <task_type> <description>", file=sys.stderr)
        sys.exit(1)
    
    task_id = sys.argv[1]
    task_type = sys.argv[2]
    description = sys.argv[3]
    
    submit_task_to_agents(task_id, task_type, description)
