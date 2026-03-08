import { sqliteTable, text, integer, unique } from "drizzle-orm/sqlite-core";
import { commands } from "./commands";

export const commandRelations = sqliteTable(
  "command_relations",
  {
    id: integer("id").primaryKey({ autoIncrement: true }),
    commandId: integer("command_id")
      .notNull()
      .references(() => commands.id, { onDelete: "cascade" }),
    relatedCmdId: integer("related_cmd_id")
      .notNull()
      .references(() => commands.id, { onDelete: "cascade" }),
    relationType: text("relation_type", {
      enum: ["related", "alternative", "prerequisite", "see_also"],
    }).notNull(),
  },
  (table) => [unique().on(table.commandId, table.relatedCmdId)]
);

export type CommandRelation = typeof commandRelations.$inferSelect;
export type NewCommandRelation = typeof commandRelations.$inferInsert;
