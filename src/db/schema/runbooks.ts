import { sqliteTable, text, integer } from "drizzle-orm/sqlite-core";
import { sql } from "drizzle-orm";
import { users } from "./users";

export const runbooks = sqliteTable("runbooks", {
  id: integer("id").primaryKey({ autoIncrement: true }),
  title: text("title").notNull(),
  slug: text("slug").notNull().unique(),
  summary: text("summary"),
  category: text("category"),
  severity: text("severity", {
    enum: ["critical", "high", "medium", "low"],
  }),
  tags: text("tags", { mode: "json" }).$type<string[]>(),
  authorId: text("author_id").references(() => users.id, {
    onDelete: "set null",
  }),
  status: text("status", { enum: ["draft", "published", "archived"] })
    .notNull()
    .default("draft"),
  version: integer("version").notNull().default(1),
  createdAt: integer("created_at", { mode: "timestamp" })
    .notNull()
    .default(sql`(unixepoch())`),
  updatedAt: integer("updated_at", { mode: "timestamp" })
    .notNull()
    .default(sql`(unixepoch())`),
});

export const runbookSteps = sqliteTable("runbook_steps", {
  id: integer("id").primaryKey({ autoIncrement: true }),
  runbookId: integer("runbook_id")
    .notNull()
    .references(() => runbooks.id, { onDelete: "cascade" }),
  stepNumber: integer("step_number").notNull(),
  title: text("title").notNull(),
  content: text("content"),
  stepType: text("step_type", {
    enum: ["action", "decision", "verification", "warning", "info"],
  })
    .notNull()
    .default("action"),
  command: text("command"),
  expectedOutput: text("expected_output"),
  onFailure: text("on_failure"),
  parentStepId: integer("parent_step_id").references(
    // eslint-disable-next-line @typescript-eslint/no-explicit-any
    (): any => runbookSteps.id,
    { onDelete: "set null" }
  ),
  decisionCondition: text("decision_condition"),
});

export type Runbook = typeof runbooks.$inferSelect;
export type NewRunbook = typeof runbooks.$inferInsert;
export type RunbookStep = typeof runbookSteps.$inferSelect;
export type NewRunbookStep = typeof runbookSteps.$inferInsert;
