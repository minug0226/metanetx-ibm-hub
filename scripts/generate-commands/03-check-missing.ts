/**
 * 03-check-missing.ts
 *
 * Compares the master command list (aix-command-list.json) with
 * what's already in the DB to find missing commands.
 *
 * Usage: npx tsx scripts/generate-commands/03-check-missing.ts
 */

import { readFileSync } from "fs";
import { resolve } from "path";
import Database from "better-sqlite3";
import { drizzle } from "drizzle-orm/better-sqlite3";
import { commands } from "../../src/db/schema/commands";
import type { CommandListEntry } from "./schemas";
import { CATEGORY_LABELS, type Category } from "./schemas";

const DB_PATH = resolve(process.cwd(), "./data/metanetx.db");
const LIST_PATH = resolve(
  process.cwd(),
  "./scripts/data/aix-command-list.json"
);

function main() {
  console.log("=== AIX Command Missing Check ===\n");

  const masterList: CommandListEntry[] = JSON.parse(
    readFileSync(LIST_PATH, "utf-8")
  );
  console.log(`Master list: ${masterList.length} commands`);

  const sqlite = new Database(DB_PATH);
  sqlite.pragma("journal_mode = WAL");
  const db = drizzle(sqlite);

  const dbCommands = db
    .select({ name: commands.name, category: commands.category })
    .from(commands)
    .all();

  const dbCommandNames = new Set(dbCommands.map((c) => c.name));
  console.log(`DB commands: ${dbCommandNames.size} commands\n`);

  const missing = masterList.filter((c) => !dbCommandNames.has(c.name));

  if (missing.length === 0) {
    console.log("All commands are in the DB!");
    return;
  }

  console.log(`Missing: ${missing.length} commands\n`);

  const byCategory = new Map<string, string[]>();
  for (const cmd of missing) {
    const list = byCategory.get(cmd.category) || [];
    list.push(cmd.name);
    byCategory.set(cmd.category, list);
  }

  const sortedCategories = [...byCategory.entries()].sort(
    (a, b) => b[1].length - a[1].length
  );

  for (const [category, cmds] of sortedCategories) {
    const label = CATEGORY_LABELS[category as Category] || category;
    console.log(`${label} (${category}): ${cmds.length} missing`);
    console.log(`  ${cmds.join(", ")}\n`);
  }

  console.log("=== Missing by category for re-generation ===\n");
  const missingByCategory: Record<string, string[]> = {};
  for (const [cat, cmds] of sortedCategories) {
    missingByCategory[cat] = cmds;
  }
  console.log(JSON.stringify(missingByCategory, null, 2));
}

main();
