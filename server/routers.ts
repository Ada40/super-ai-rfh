import { COOKIE_NAME } from "@shared/const";
import { getSessionCookieOptions } from "./_core/cookies";
import { systemRouter } from "./_core/systemRouter";
import { publicProcedure, router, protectedProcedure } from "./_core/trpc";
import { z } from "zod";
import * as db from "./db";
import { nanoid } from "nanoid";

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
        
        await db.createTask({
          taskId,
          userId: ctx.user.id,
          taskType: input.taskType,
          description: input.description,
          status: "pending",
        });
        
        // TODO: Send task to I-Agent via gRPC
        // For now, just return the task ID
        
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
