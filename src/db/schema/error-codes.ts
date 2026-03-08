import { sqliteTable, text, integer } from "drizzle-orm/sqlite-core";
import { sql } from "drizzle-orm";
import { runbooks } from "./runbooks";

export const errorCodes = sqliteTable("error_codes", {
  id: integer("id").primaryKey({ autoIncrement: true }),
  identifier: text("identifier").notNull().unique(),
  label: text("label"),
  description: text("description"),
  errorClass: text("error_class", { enum: ["H", "S", "O", "U"] }),
  errorType: text("error_type", {
    enum: ["PERM", "TEMP", "PERF", "PEND", "INFO", "UNKN"],
  }),
  severity: text("severity", {
    enum: ["critical", "high", "medium", "low", "info"],
  })
    .notNull()
    .default("medium"),
  resourceName: text("resource_name"),
  resourceClass: text("resource_class"),
  probableCauses: text("probable_causes", { mode: "json" }).$type<string[]>(),
  recommendedActions: text("recommended_actions", {
    mode: "json",
  }).$type<string[]>(),
  runbookId: integer("runbook_id").references(() => runbooks.id, {
    onDelete: "set null",
  }),
  createdAt: integer("created_at", { mode: "timestamp" })
    .notNull()
    .default(sql`(unixepoch())`),
  updatedAt: integer("updated_at", { mode: "timestamp" })
    .notNull()
    .default(sql`(unixepoch())`),
});

export type ErrorCode = typeof errorCodes.$inferSelect;
export type NewErrorCode = typeof errorCodes.$inferInsert;
