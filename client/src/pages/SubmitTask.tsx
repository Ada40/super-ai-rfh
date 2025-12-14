import { useState } from "react";
import { trpc } from "@/lib/trpc";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Textarea } from "@/components/ui/textarea";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { toast } from "sonner";
import { Loader2, Send, Sparkles } from "lucide-react";
import { useLocation } from "wouter";

export default function SubmitTask() {
  const [, setLocation] = useLocation();
  const [taskType, setTaskType] = useState("text_generation");
  const [description, setDescription] = useState("");
  
  const submitMutation = trpc.rfh.submitTask.useMutation({
    onSuccess: (data) => {
      toast.success("Task submitted successfully!", {
        description: `Task ID: ${data.taskId}`,
      });
      setDescription("");
      setLocation("/");
    },
    onError: (error) => {
      toast.error("Failed to submit task", {
        description: error.message,
      });
    },
  });

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!description.trim()) {
      toast.error("Please enter a task description");
      return;
    }
    submitMutation.mutate({ taskType, description });
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-950 via-slate-900 to-slate-950">
      <div className="border-b border-slate-800 bg-slate-950/50 backdrop-blur-xl">
        <div className="container py-8">
          <div className="flex items-center gap-4">
            <div className="p-3 bg-gradient-to-br from-violet-500 to-purple-600 rounded-xl">
              <Sparkles className="w-8 h-8 text-white" />
            </div>
            <div>
              <h1 className="text-4xl font-bold bg-gradient-to-r from-violet-400 to-purple-400 bg-clip-text text-transparent">
                Submit Task
              </h1>
              <p className="text-slate-400 mt-1">
                Create a new task for the RFH multi-agent system
              </p>
            </div>
          </div>
        </div>
      </div>

      <div className="container py-8">
        <div className="max-w-3xl mx-auto">
          <Card className="bg-slate-900/50 border-slate-800 backdrop-blur-sm">
            <CardHeader>
              <CardTitle className="text-white">Task Configuration</CardTitle>
              <CardDescription className="text-slate-400">
                Configure your task parameters and submit to the RFH engine
              </CardDescription>
            </CardHeader>
            <CardContent>
              <form onSubmit={handleSubmit} className="space-y-6">
                <div className="space-y-2">
                  <label className="text-sm font-medium text-white">Task Type</label>
                  <Select value={taskType} onValueChange={setTaskType}>
                    <SelectTrigger className="bg-slate-950/50 border-slate-700 text-white">
                      <SelectValue />
                    </SelectTrigger>
                    <SelectContent className="bg-slate-900 border-slate-700">
                      <SelectItem value="text_generation">Text Generation</SelectItem>
                      <SelectItem value="code_generation">Code Generation</SelectItem>
                      <SelectItem value="analysis">Analysis</SelectItem>
                      <SelectItem value="other">Other</SelectItem>
                    </SelectContent>
                  </Select>
                </div>

                <div className="space-y-2">
                  <label className="text-sm font-medium text-white">Task Description</label>
                  <Textarea
                    value={description}
                    onChange={(e) => setDescription(e.target.value)}
                    placeholder="Describe your task in detail..."
                    className="min-h-[200px] bg-slate-950/50 border-slate-700 text-white placeholder:text-slate-500 resize-none"
                  />
                  <p className="text-xs text-slate-500">
                    The RFH system will process your task through the triadic harmony layers
                  </p>
                </div>

                <div className="flex gap-3">
                  <Button
                    type="submit"
                    disabled={submitMutation.isPending}
                    className="flex-1 bg-gradient-to-r from-violet-600 to-purple-600 hover:from-violet-700 hover:to-purple-700 text-white"
                  >
                    {submitMutation.isPending ? (
                      <>
                        <Loader2 className="w-4 h-4 mr-2 animate-spin" />
                        Processing...
                      </>
                    ) : (
                      <>
                        <Send className="w-4 h-4 mr-2" />
                        Submit Task
                      </>
                    )}
                  </Button>
                  <Button
                    type="button"
                    variant="outline"
                    onClick={() => setLocation("/")}
                    className="border-slate-700 text-slate-300 hover:bg-slate-800"
                  >
                    Cancel
                  </Button>
                </div>
              </form>
            </CardContent>
          </Card>

          {/* Info Card */}
          <Card className="mt-6 bg-slate-900/30 border-slate-800/50">
            <CardContent className="py-6">
              <h3 className="text-white font-semibold mb-3">How it works</h3>
              <div className="space-y-2 text-sm text-slate-400">
                <p>1. <span className="text-violet-400 font-medium">I-Agent (Input)</span> receives your task</p>
                <p>2. <span className="text-violet-400 font-medium">C-Agent 1 (Synthesis)</span> maps it to the Harmonic Data Structure</p>
                <p>3. <span className="text-violet-400 font-medium">C-Agent 2 (Recursion)</span> applies recursive fractal logic</p>
                <p>4. <span className="text-violet-400 font-medium">C-Agent 3 (Coordination)</span> validates and formulates the output</p>
              </div>
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  );
}
