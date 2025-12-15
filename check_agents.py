#!/usr/bin/env python3
import sys
sys.path.append('/home/ubuntu/super_ai_rfh/server/agents')
from db_client import AgentDBClient

db = AgentDBClient()
cursor = db.connection.cursor()
cursor.execute('SELECT agentName, agentType, status, port FROM agents')
print('Registered agents:')
for row in cursor.fetchall():
    print(f'  {row[0]} ({row[1]}) - {row[2]} on port {row[3]}')
cursor.close()
