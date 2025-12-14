import { int, mysqlEnum, mysqlTable, text, timestamp, varchar, double, boolean } from "drizzle-orm/mysql-core";

export const users = mysqlTable("users", {
  id: int("id").autoincrement().primaryKey(),
  openId: varchar("openId", { length: 64 }).notNull().unique(),
  name: text("name"),
  email: varchar("email", { length: 320 }),
  loginMethod: varchar("loginMethod", { length: 64 }),
  role: mysqlEnum("role", ["user", "admin"]).default("user").notNull(),
  createdAt: timestamp("createdAt").defaultNow().notNull(),
  updatedAt: timestamp("updatedAt").defaultNow().onUpdateNow().notNull(),
  lastSignedIn: timestamp("lastSignedIn").defaultNow().notNull(),
});

export type User = typeof users.$inferSelect;
export type InsertUser = typeof users.$inferInsert;

// Tasks submitted to the RFH system
export const tasks = mysqlTable("tasks", {
  id: int("id").autoincrement().primaryKey(),
  taskId: varchar("taskId", { length: 64 }).notNull().unique(),
  userId: int("userId").references(() => users.id),
  taskType: varchar("taskType", { length: 64 }).notNull(),
  description: text("description").notNull(),
  status: mysqlEnum("status", ["pending", "processing", "success", "error"]).default("pending").notNull(),
  finalStateValue: double("finalStateValue"),
  message: text("message"),
  outputData: text("outputData"),
  createdAt: timestamp("createdAt").defaultNow().notNull(),
  updatedAt: timestamp("updatedAt").defaultNow().onUpdateNow().notNull(),
});

export type Task = typeof tasks.$inferSelect;
export type InsertTask = typeof tasks.$inferInsert;

// Harmonic Data Structure snapshots for visualization
export const harmonicStates = mysqlTable("harmonicStates", {
  id: int("id").autoincrement().primaryKey(),
  taskId: varchar("taskId", { length: 64 }).notNull(),
  agentType: varchar("agentType", { length: 64 }).notNull(), // "synthesis", "recursion", "coordination"
  nFast: double("nFast"),
  nMedium: double("nMedium"),
  nSlow: double("nSlow"),
  kFundamental: double("kFundamental"),
  resonanceScore: double("resonanceScore"),
  recursionDepth: int("recursionDepth"),
  currentState: double("currentState"),
  isStable: boolean("isStable"),
  createdAt: timestamp("createdAt").defaultNow().notNull(),
});

export type HarmonicState = typeof harmonicStates.$inferSelect;
export type InsertHarmonicState = typeof harmonicStates.$inferInsert;

// Agent status tracking
export const agents = mysqlTable("agents", {
  id: int("id").autoincrement().primaryKey(),
  agentName: varchar("agentName", { length: 64 }).notNull().unique(),
  agentType: varchar("agentType", { length: 64 }).notNull(), // "i-agent", "c-agent"
  status: mysqlEnum("status", ["online", "offline", "error"]).default("offline").notNull(),
  lastHeartbeat: timestamp("lastHeartbeat"),
  port: int("port"),
  metadata: text("metadata"),
  createdAt: timestamp("createdAt").defaultNow().notNull(),
  updatedAt: timestamp("updatedAt").defaultNow().onUpdateNow().notNull(),
});

export type Agent = typeof agents.$inferSelect;
export type InsertAgent = typeof agents.$inferInsert;
