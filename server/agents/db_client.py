"""
Database Client for Agent Registration
Allows Python agents to register themselves in the database.
RFH Framework by Adam Lee Hatchett
"""

import os
import mysql.connector
from datetime import datetime
from typing import Optional


class AgentDBClient:
    """Database client for agent registration and status updates."""
    
    def __init__(self):
        self.db_url = os.getenv('DATABASE_URL')
        if not self.db_url:
            raise ValueError("DATABASE_URL not found in environment")
        
        # Parse MySQL connection string
        # Format: mysql://user:password@host:port/database
        self.connection = None
        self._connect()
    
    def _connect(self):
        """Establish database connection."""
        try:
            # Parse connection string
            url = self.db_url.replace('mysql://', '')
            if '@' in url:
                auth, host_db = url.split('@')
                user, password = auth.split(':')
            else:
                raise ValueError("Invalid DATABASE_URL format")
            
            if '/' in host_db:
                host_port, database = host_db.split('/', 1)
                # Remove query parameters from database name
                if '?' in database:
                    database = database.split('?')[0]
            else:
                raise ValueError("Invalid DATABASE_URL format")
            
            if ':' in host_port:
                host, port = host_port.split(':')
                port = int(port)
            else:
                host = host_port
                port = 3306
            
            self.connection = mysql.connector.connect(
                host=host,
                port=port,
                user=user,
                password=password,
                database=database,
                ssl_disabled=False
            )
            
            print(f"[DB Client] Connected to database: {database}@{host}")
            
        except Exception as e:
            print(f"[DB Client] Failed to connect to database: {e}")
            self.connection = None
    
    def register_agent(
        self,
        agent_name: str,
        agent_type: str,
        port: int,
        metadata: Optional[str] = None
    ) -> bool:
        """
        Register an agent in the database.
        
        Args:
            agent_name: Unique agent name
            agent_type: Type of agent (i-agent or c-agent)
            port: gRPC server port
            metadata: Optional JSON metadata
            
        Returns:
            True if successful, False otherwise
        """
        if not self.connection:
            print("[DB Client] No database connection")
            return False
        
        try:
            cursor = self.connection.cursor()
            
            # Upsert agent record
            query = """
                INSERT INTO agents (agentName, agentType, status, port, metadata, lastHeartbeat)
                VALUES (%s, %s, %s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE
                    status = VALUES(status),
                    port = VALUES(port),
                    metadata = VALUES(metadata),
                    lastHeartbeat = VALUES(lastHeartbeat),
                    updatedAt = CURRENT_TIMESTAMP
            """
            
            values = (
                agent_name,
                agent_type,
                'online',
                port,
                metadata,
                datetime.now()
            )
            
            cursor.execute(query, values)
            self.connection.commit()
            cursor.close()
            
            print(f"[DB Client] Agent registered: {agent_name} ({agent_type}) on port {port}")
            return True
            
        except Exception as e:
            print(f"[DB Client] Failed to register agent: {e}")
            return False
    
    def update_heartbeat(self, agent_name: str) -> bool:
        """
        Update agent heartbeat timestamp.
        
        Args:
            agent_name: Agent name
            
        Returns:
            True if successful, False otherwise
        """
        if not self.connection:
            return False
        
        try:
            cursor = self.connection.cursor()
            
            query = """
                UPDATE agents
                SET lastHeartbeat = %s, status = 'online', updatedAt = CURRENT_TIMESTAMP
                WHERE agentName = %s
            """
            
            cursor.execute(query, (datetime.now(), agent_name))
            self.connection.commit()
            cursor.close()
            
            return True
            
        except Exception as e:
            print(f"[DB Client] Failed to update heartbeat: {e}")
            return False
    
    def close(self):
        """Close database connection."""
        if self.connection:
            self.connection.close()
            print("[DB Client] Database connection closed")
