import { sqliteTable, text, integer } from "drizzle-orm/sqlite-core";
import { sql } from "drizzle-orm";
import { users } from "./users";

export const commands = sqliteTable("commands", {
  id: integer("id").primaryKey({ autoIncrement: true }),
  name: text("name").notNull().unique(),
  synopsis: text("synopsis"),
  description: text("description"),
  category: text("category"),
  aixVersions: text("aix_versions", { mode: "json" }).$type<string[]>(),
  tips: text("tips"),
  dangerLevel: text("danger_level", {
    enum: ["safe", "caution", "dangerous"],
  })
    .notNull()
    .default("safe"),
  requiresRoot: integer("requires_root", { mode: "boolean" })
    .notNull()
    .default(false),
  seeAlso: text("see_also", { mode: "json" }).$type<string[]>(),
  source: text("source"),
  status: text("status", { enum: ["draft", "reviewed", "verified"] })
    .notNull()
    .default("draft"),
  viewCount: integer("view_count").notNull().default(0),
  createdAt: integer("created_at", { mode: "timestamp" })
    .notNull()
    .default(sql`(unixepoch())`),
  updatedAt: integer("updated_at", { mode: "timestamp" })
    .notNull()
    .default(sql`(unixepoch())`),
});

export const commandOptions = sqliteTable("command_options", {
  id: integer("id").primaryKey({ autoIncrement: true }),
  commandId: integer("command_id")
    .notNull()
    .references(() => commands.id, { onDelete: "cascade" }),
  flag: text("flag").notNull(),
  description: text("description"),
  sortOrder: integer("sort_order").notNull().default(0),
});

export const commandExamples = sqliteTable("command_examples", {
  id: integer("id").primaryKey({ autoIncrement: true }),
  commandId: integer("command_id")
    .notNull()
    .references(() => commands.id, { onDelete: "cascade" }),
  title: text("title").notNull(),
  command: text("command").notNull(),
  explanation: text("explanation"),
  sortOrder: integer("sort_order").notNull().default(0),
  addedBy: text("added_by").references(() => users.id, {
    onDelete: "set null",
  }),
  createdAt: integer("created_at", { mode: "timestamp" })
    .notNull()
    .default(sql`(unixepoch())`),
});

export const commandErrors = sqliteTable("command_errors", {
  id: integer("id").primaryKey({ autoIncrement: true }),
  commandId: integer("command_id")
    .notNull()
    .references(() => commands.id, { onDelete: "cascade" }),
  error: text("error").notNull(),
  cause: text("cause"),
  solution: text("solution"),
  sortOrder: integer("sort_order").notNull().default(0),
});

export type Command = typeof commands.$inferSelect;
export type NewCommand = typeof commands.$inferInsert;
export type CommandOption = typeof commandOptions.$inferSelect;
export type CommandExample = typeof commandExamples.$inferSelect;
export type CommandError = typeof commandErrors.$inferSelect;
