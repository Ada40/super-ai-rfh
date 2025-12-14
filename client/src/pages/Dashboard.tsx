import { trpc } from "@/lib/trpc";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Loader2, Activity, Cpu, Network, Zap } from "lucide-react";
import { useLocation } from "wouter";

export default function Dashboard() {
  const [, setLocation] = useLocation();
  const { data: agents, isLoading: agentsLoading } = trpc.rfh.getAgents.useQuery();
  const { data: tasks, isLoading: tasksLoading } = trpc.rfh.getRecentTasks.useQuery();

  const getAgentStatusColor = (status: string) => {
    switch (status) {
      case "online": return "bg-green-500";
      case "offline": return "bg-gray-500";
      case "error": return "bg-red-500";
      default: return "bg-gray-500";
    }
  };

  const getTaskStatusColor = (status: string) => {
    switch (status) {
      case "success": return "bg-green-500/20 text-green-400 border-green-500/50";
      case "error": return "bg-red-500/20 text-red-400 border-red-500/50";
      case "processing": return "bg-blue-500/20 text-blue-400 border-blue-500/50";
      case "pending": return "bg-yellow-500/20 text-yellow-400 border-yellow-500/50";
      default: return "bg-gray-500/20 text-gray-400 border-gray-500/50";
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-950 via-slate-900 to-slate-950">
      {/* Header */}
      <div className="border-b border-slate-800 bg-slate-950/50 backdrop-blur-xl">
        <div className="container py-8">
          <div className="flex items-center gap-4">
            <div className="p-3 bg-gradient-to-br from-violet-500 to-purple-600 rounded-xl">
              <Network className="w-8 h-8 text-white" />
            </div>
            <div>
              <h1 className="text-4xl font-bold bg-gradient-to-r from-violet-400 to-purple-400 bg-clip-text text-transparent">
                Super AI RFH Engine
              </h1>
              <p className="text-slate-400 mt-1">
                Recursive Fractal Harmonics Multi-Agent System
              </p>
            </div>
          </div>
        </div>
      </div>

      <div className="container py-8">
        <div className="mb-6">
          <Button
            onClick={() => setLocation('/submit')}
            className="bg-gradient-to-r from-violet-600 to-purple-600 hover:from-violet-700 hover:to-purple-700 text-white"
          >
            <Zap className="w-4 h-4 mr-2" />
            Submit New Task
          </Button>
        </div>

        {/* Agent Status Grid */}
        <div className="mb-8">
          <h2 className="text-2xl font-semibold text-white mb-4 flex items-center gap-2">
            <Cpu className="w-6 h-6 text-violet-400" />
            Agent Status
          </h2>
          
          {agentsLoading ? (
            <div className="flex items-center justify-center py-12">
              <Loader2 className="w-8 h-8 animate-spin text-violet-400" />
            </div>
          ) : agents && agents.length > 0 ? (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
              {agents.map((agent) => (
                <Card key={agent.id} className="bg-slate-900/50 border-slate-800 backdrop-blur-sm hover:border-violet-500/50 transition-colors">
                  <CardHeader className="pb-3">
                    <div className="flex items-center justify-between">
                      <CardTitle className="text-lg text-white">{agent.agentName}</CardTitle>
                      <div className={`w-3 h-3 rounded-full ${getAgentStatusColor(agent.status)} animate-pulse`} />
                    </div>
                    <CardDescription className="text-slate-400">{agent.agentType}</CardDescription>
                  </CardHeader>
                  <CardContent>
                    <div className="space-y-2 text-sm">
                      <div className="flex justify-between text-slate-400">
                        <span>Status:</span>
                        <span className="text-white font-medium">{agent.status}</span>
                      </div>
                      {agent.port && (
                        <div className="flex justify-between text-slate-400">
                          <span>Port:</span>
                          <span className="text-white font-mono">{agent.port}</span>
                        </div>
                      )}
                    </div>
                  </CardContent>
                </Card>
              ))}
            </div>
          ) : (
            <Card className="bg-slate-900/50 border-slate-800">
              <CardContent className="py-12 text-center text-slate-400">
                No agents registered yet. Start the agent servers to see them here.
              </CardContent>
            </Card>
          )}
        </div>

        {/* Recent Tasks */}
        <div>
          <h2 className="text-2xl font-semibold text-white mb-4 flex items-center gap-2">
            <Activity className="w-6 h-6 text-violet-400" />
            Recent Tasks
          </h2>
          
          {tasksLoading ? (
            <div className="flex items-center justify-center py-12">
              <Loader2 className="w-8 h-8 animate-spin text-violet-400" />
            </div>
          ) : tasks && tasks.length > 0 ? (
            <div className="space-y-3">
              {tasks.map((task) => (
                <Card key={task.id} className="bg-slate-900/50 border-slate-800 backdrop-blur-sm hover:border-violet-500/50 transition-colors">
                  <CardContent className="py-4">
                    <div className="flex items-start justify-between gap-4">
                      <div className="flex-1 min-w-0">
                        <div className="flex items-center gap-3 mb-2">
                          <Badge className={`${getTaskStatusColor(task.status)} border`}>
                            {task.status}
                          </Badge>
                          <span className="text-xs text-slate-500 font-mono">{task.taskId}</span>
                        </div>
                        <p className="text-white font-medium mb-1">{task.taskType}</p>
                        <p className="text-sm text-slate-400 line-clamp-2">{task.description}</p>
                        {task.message && (
                          <p className="text-xs text-slate-500 mt-2 line-clamp-1">{task.message}</p>
                        )}
                      </div>
                      <div className="text-right text-sm text-slate-500 whitespace-nowrap">
                        {new Date(task.createdAt).toLocaleString()}
                      </div>
                    </div>
                  </CardContent>
                </Card>
              ))}
            </div>
          ) : (
            <Card className="bg-slate-900/50 border-slate-800">
              <CardContent className="py-12 text-center text-slate-400">
                No tasks submitted yet. Use the Submit Task interface to create your first task.
              </CardContent>
            </Card>
          )}
        </div>
      </div>
    </div>
  );
}
