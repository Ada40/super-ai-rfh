import { COOKIE_NAME } from "@shared/const";
import { getSessionCookieOptions } from "./_core/cookies";
import { systemRouter } from "./_core/systemRouter";
import { publicProcedure, router, protectedProcedure } from "./_core/trpc";
import { z } from "zod";
import * as db from "./db";
import { nanoid } from "nanoid";
import { exec } from "child_process";
import { promisify } from "util";
import path from "path";

const execAsync = promisify(exec);

export const appRouter = router({
  system: systemRouter,
  auth: router({
    me: publicProcedure.query(opts => opts.ctx.user),
    logout: publicProcedure.mutation(({ ctx }) => {
      const cookieOptions = getSessionCookieOptions(ctx.req);
      ctx.res.clearCookie(COOKIE_NAME, { ...cookieOptions, maxAge: -1 });
      return {
        success: true,
      } as const;
    }),
  }),

  rfh: router({
    // Submit a new task to the RFH system
    submitTask: protectedProcedure
      .input(z.object({
        taskType: z.string(),
        description: z.string(),
      }))
      .mutation(async ({ input, ctx }) => {
        const taskId = nanoid(10);
        
        // Create task in database
        await db.createTask({
          taskId,
          userId: ctx.user.id,
          taskType: input.taskType,
          description: input.description,
          status: "pending",
        });
        
        // Send task to I-Agent via Python gRPC client (async, don't wait)
        const pythonScript = path.join(process.cwd(), 'server', 'grpc_client.py');
        const venvPython = path.join(process.cwd(), 'venv', 'bin', 'python');
        
        // Execute in background without blocking
        setImmediate(async () => {
          try {
            await db.updateTaskStatus(taskId, "processing");
            
            const command = `${venvPython} ${pythonScript} "${taskId}" "${input.taskType}" "${input.description.replace(/"/g, '\\"')}"`;
            const { stdout, stderr } = await execAsync(command, { timeout: 120000 });
            
            if (stderr && !stderr.includes('Warning')) {
              console.error(`[RFH] Agent pipeline error for task ${taskId}:`, stderr);
              await db.updateTaskStatus(taskId, "error", stderr);
            } else {
              const result = JSON.parse(stdout);
              await db.updateTaskStatus(
                taskId,
                result.status as any,
                result.message,
                undefined,
                undefined
              );
            }
          } catch (error: any) {
            console.error(`[RFH] Failed to process task ${taskId}:`, error);
            await db.updateTaskStatus(taskId, "error", error.message || "Unknown error");
          }
        });
        
        return { taskId, status: "pending" };
      }),
    
    // Get task status and result
    getTask: protectedProcedure
      .input(z.object({ taskId: z.string() }))
      .query(async ({ input }) => {
        const task = await db.getTaskByTaskId(input.taskId);
        return task;
      }),
    
    // Get recent tasks
    getRecentTasks: protectedProcedure
      .query(async () => {
        const tasks = await db.getRecentTasks(20);
        return tasks;
      }),
    
    // Get harmonic states for a task
    getHarmonicStates: protectedProcedure
      .input(z.object({ taskId: z.string() }))
      .query(async ({ input }) => {
        const states = await db.getHarmonicStatesByTaskId(input.taskId);
        return states;
      }),
    
    // Get all agents status
    getAgents: publicProcedure
      .query(async () => {
        const agents = await db.getAllAgents();
        return agents;
      }),
  }),
});

export type AppRouter = typeof appRouter;
