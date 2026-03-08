import { sqliteTable, text, integer } from "drizzle-orm/sqlite-core";
import { sql } from "drizzle-orm";
import { commands } from "./commands";
import { users } from "./users";

export const commandWikiEdits = sqliteTable("command_wiki_edits", {
  id: integer("id").primaryKey({ autoIncrement: true }),
  commandId: integer("command_id")
    .notNull()
    .references(() => commands.id, { onDelete: "cascade" }),
  userId: text("user_id")
    .notNull()
    .references(() => users.id, { onDelete: "cascade" }),
  field: text("field").notNull(),
  oldValue: text("old_value"),
  newValue: text("new_value"),
  comment: text("comment"),
  createdAt: integer("created_at", { mode: "timestamp" })
    .notNull()
    .default(sql`(unixepoch())`),
});

export type CommandWikiEdit = typeof commandWikiEdits.$inferSelect;
export type NewCommandWikiEdit = typeof commandWikiEdits.$inferInsert;
