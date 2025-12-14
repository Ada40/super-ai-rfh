import { eq } from "drizzle-orm";
import { drizzle } from "drizzle-orm/mysql2";
import { InsertUser, users, tasks, harmonicStates, agents, InsertTask, InsertHarmonicState, InsertAgent } from "../drizzle/schema";
import { ENV } from './_core/env';

let _db: ReturnType<typeof drizzle> | null = null;

export async function getDb() {
  if (!_db && process.env.DATABASE_URL) {
    try {
      _db = drizzle(process.env.DATABASE_URL);
    } catch (error) {
      console.warn("[Database] Failed to connect:", error);
      _db = null;
    }
  }
  return _db;
}

export async function upsertUser(user: InsertUser): Promise<void> {
  if (!user.openId) {
    throw new Error("User openId is required for upsert");
  }

  const db = await getDb();
  if (!db) {
    console.warn("[Database] Cannot upsert user: database not available");
    return;
  }

  try {
    const values: InsertUser = {
      openId: user.openId,
    };
    const updateSet: Record<string, unknown> = {};

    const textFields = ["name", "email", "loginMethod"] as const;
    type TextField = (typeof textFields)[number];

    const assignNullable = (field: TextField) => {
      const value = user[field];
      if (value === undefined) return;
      const normalized = value ?? null;
      values[field] = normalized;
      updateSet[field] = normalized;
    };

    textFields.forEach(assignNullable);

    if (user.lastSignedIn !== undefined) {
      values.lastSignedIn = user.lastSignedIn;
      updateSet.lastSignedIn = user.lastSignedIn;
    }
    if (user.role !== undefined) {
      values.role = user.role;
      updateSet.role = user.role;
    } else if (user.openId === ENV.ownerOpenId) {
      values.role = 'admin';
      updateSet.role = 'admin';
    }

    if (!values.lastSignedIn) {
      values.lastSignedIn = new Date();
    }

    if (Object.keys(updateSet).length === 0) {
      updateSet.lastSignedIn = new Date();
    }

    await db.insert(users).values(values).onDuplicateKeyUpdate({
      set: updateSet,
    });
  } catch (error) {
    console.error("[Database] Failed to upsert user:", error);
    throw error;
  }
}

export async function getUserByOpenId(openId: string) {
  const db = await getDb();
  if (!db) {
    console.warn("[Database] Cannot get user: database not available");
    return undefined;
  }

  const result = await db.select().from(users).where(eq(users.openId, openId)).limit(1);

  return result.length > 0 ? result[0] : undefined;
}

// RFH System Database Functions

export async function createTask(task: InsertTask) {
  const db = await getDb();
  if (!db) throw new Error("Database not available");
  
  const result = await db.insert(tasks).values(task);
  return result;
}

export async function getTaskByTaskId(taskId: string) {
  const db = await getDb();
  if (!db) return undefined;
  
  const result = await db.select().from(tasks).where(eq(tasks.taskId, taskId)).limit(1);
  return result.length > 0 ? result[0] : undefined;
}

export async function updateTaskStatus(taskId: string, status: "pending" | "processing" | "success" | "error", message?: string, outputData?: string, finalStateValue?: number) {
  const db = await getDb();
  if (!db) throw new Error("Database not available");
  
  const updateData: any = { status, updatedAt: new Date() };
  if (message !== undefined) updateData.message = message;
  if (outputData !== undefined) updateData.outputData = outputData;
  if (finalStateValue !== undefined) updateData.finalStateValue = finalStateValue;
  
  await db.update(tasks).set(updateData).where(eq(tasks.taskId, taskId));
}

export async function getRecentTasks(limit: number = 20) {
  const db = await getDb();
  if (!db) return [];
  
  const result = await db.select().from(tasks).orderBy(tasks.createdAt).limit(limit);
  return result;
}

export async function saveHarmonicState(state: InsertHarmonicState) {
  const db = await getDb();
  if (!db) throw new Error("Database not available");
  
  await db.insert(harmonicStates).values(state);
}

export async function getHarmonicStatesByTaskId(taskId: string) {
  const db = await getDb();
  if (!db) return [];
  
  const result = await db.select().from(harmonicStates).where(eq(harmonicStates.taskId, taskId));
  return result;
}

export async function upsertAgent(agent: InsertAgent) {
  const db = await getDb();
  if (!db) throw new Error("Database not available");
  
  await db.insert(agents).values(agent).onDuplicateKeyUpdate({
    set: {
      status: agent.status,
      lastHeartbeat: agent.lastHeartbeat,
      metadata: agent.metadata,
      updatedAt: new Date(),
    },
  });
}

export async function getAllAgents() {
  const db = await getDb();
  if (!db) return [];
  
  const result = await db.select().from(agents);
  return result;
}
