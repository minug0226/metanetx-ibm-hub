/**
 * 02-validate-insert.ts
 *
 * Reads generated JSON files from scripts/data/results/{category}.json,
 * validates each command against the zod schema,
 * and inserts into the SQLite DB via Drizzle ORM.
 *
 * Usage: npx tsx scripts/generate-commands/02-validate-insert.ts [category]
 *   - If category is provided, only processes that category
 *   - If no category, processes all JSON files in results/
 */

import { readdirSync, readFileSync } from "fs";
import { resolve } from "path";
import Database from "better-sqlite3";
import { drizzle } from "drizzle-orm/better-sqlite3";
import { eq } from "drizzle-orm";
import {
  commands,
  commandOptions,
  commandExamples,
  commandErrors,
} from "../../src/db/schema/commands";
import { GeneratedCommandSchema, type GeneratedCommand } from "./schemas";

const DB_PATH = resolve(process.cwd(), "./data/metanetx.db");
const RESULTS_DIR = resolve(process.cwd(), "./scripts/data/results");

function createDb() {
  const sqlite = new Database(DB_PATH);
  sqlite.pragma("journal_mode = WAL");
  sqlite.pragma("foreign_keys = ON");
  return drizzle(sqlite);
}

function loadResultFile(filePath: string): unknown[] {
  const raw = readFileSync(filePath, "utf-8");
  const parsed = JSON.parse(raw);
  if (Array.isArray(parsed)) return parsed;
  if (parsed.commands && Array.isArray(parsed.commands)) return parsed.commands;
  throw new Error(`Unexpected format in ${filePath}`);
}

function validateCommand(data: unknown, index: number, file: string): GeneratedCommand | null {
  const result = GeneratedCommandSchema.safeParse(data);
  if (!result.success) {
    console.error(`  [FAIL] Entry #${index} in ${file}:`);
    for (const issue of result.error.issues) {
      console.error(`    - ${issue.path.join(".")}: ${issue.message}`);
    }
    return null;
  }
  return result.data;
}

async function insertCommand(db: ReturnType<typeof createDb>, cmd: GeneratedCommand) {
  const existing = db
    .select({ id: commands.id })
    .from(commands)
    .where(eq(commands.name, cmd.name))
    .get();

  if (existing) {
    console.log(`  [SKIP] ${cmd.name} (already exists, id=${existing.id})`);
    return { action: "skipped" as const, name: cmd.name };
  }

  const [inserted] = db
    .insert(commands)
    .values({
      name: cmd.name,
      synopsis: cmd.synopsis,
      description: cmd.description,
      category: cmd.category,
      aixVersions: cmd.aix_versions,
      tips: cmd.tips,
      dangerLevel: cmd.danger_level,
      requiresRoot: cmd.requires_root,
      seeAlso: cmd.see_also,
      source: "ai-generated",
      status: "draft",
    })
    .returning({ id: commands.id });

  const commandId = inserted.id;

  if (cmd.options.length > 0) {
    db.insert(commandOptions)
      .values(
        cmd.options.map((opt, i) => ({
          commandId,
          flag: opt.flag,
          description: opt.description,
          sortOrder: i,
        }))
      )
      .run();
  }

  if (cmd.examples.length > 0) {
    db.insert(commandExamples)
      .values(
        cmd.examples.map((ex, i) => ({
          commandId,
          title: ex.title,
          command: ex.command,
          explanation: ex.explanation,
          sortOrder: i,
        }))
      )
      .run();
  }

  if (cmd.common_errors.length > 0) {
    db.insert(commandErrors)
      .values(
        cmd.common_errors.map((err, i) => ({
          commandId,
          error: err.error,
          cause: err.cause,
          solution: err.solution,
          sortOrder: i,
        }))
      )
      .run();
  }

  console.log(`  [OK] ${cmd.name} (id=${commandId})`);
  return { action: "inserted" as const, name: cmd.name };
}

async function main() {
  const targetCategory = process.argv[2];

  console.log("=== AIX Command Data Validator & Inserter ===\n");
  console.log(`DB: ${DB_PATH}`);
  console.log(`Results dir: ${RESULTS_DIR}\n`);

  const db = createDb();

  let files: string[];
  if (targetCategory) {
    files = [`${targetCategory}.json`];
  } else {
    files = readdirSync(RESULTS_DIR).filter((f) => f.endsWith(".json"));
  }

  if (files.length === 0) {
    console.log("No result files found. Generate data first.");
    return;
  }

  let totalInserted = 0;
  let totalSkipped = 0;
  let totalFailed = 0;

  for (const file of files) {
    const filePath = resolve(RESULTS_DIR, file);
    console.log(`\nProcessing: ${file}`);

    let rawEntries: unknown[];
    try {
      rawEntries = loadResultFile(filePath);
    } catch (err) {
      console.error(`  [ERROR] Failed to load ${file}: ${err}`);
      continue;
    }

    console.log(`  Found ${rawEntries.length} entries`);

    for (let i = 0; i < rawEntries.length; i++) {
      const validated = validateCommand(rawEntries[i], i, file);
      if (!validated) {
        totalFailed++;
        continue;
      }

      const result = await insertCommand(db, validated);
      if (result.action === "inserted") totalInserted++;
      if (result.action === "skipped") totalSkipped++;
    }
  }

  console.log("\n=== Summary ===");
  console.log(`Inserted: ${totalInserted}`);
  console.log(`Skipped:  ${totalSkipped}`);
  console.log(`Failed:   ${totalFailed}`);
  console.log(`Total:    ${totalInserted + totalSkipped + totalFailed}`);
}

main().catch(console.error);
