import { z } from "zod";

export const CATEGORIES = [
  "filesystem",
  "lvm",
  "network",
  "user-mgmt",
  "process",
  "device",
  "performance",
  "backup",
  "printing",
  "nim",
  "hacmp",
  "hmc",
  "wpar",
  "aio",
  "security",
  "package",
  "diagnostic",
  "scheduling",
  "text",
  "shell",
  "storage",
  "tape",
  "system",
  "compiler",
  "odm",
  "smit",
  "src",
  "ras",
  "crypto",
  "misc",
] as const;

export type Category = (typeof CATEGORIES)[number];

export const CATEGORY_LABELS: Record<Category, string> = {
  filesystem: "파일시스템",
  lvm: "LVM (논리 볼륨)",
  network: "네트워크",
  "user-mgmt": "사용자/보안",
  process: "프로세스",
  device: "디바이스",
  performance: "성능",
  backup: "백업/복구",
  printing: "프린팅",
  nim: "NIM",
  hacmp: "HA/클러스터",
  hmc: "HMC/LPAR",
  wpar: "WPAR",
  aio: "Async I/O",
  security: "보안/감사",
  package: "패키지",
  diagnostic: "진단",
  scheduling: "스케줄링",
  text: "텍스트 처리",
  shell: "쉘/스크립팅",
  storage: "스토리지",
  tape: "테이프",
  system: "시스템 관리",
  compiler: "컴파일러/개발",
  odm: "ODM",
  smit: "SMIT",
  src: "SRC",
  ras: "RAS",
  crypto: "암호화",
  misc: "기타",
};

export const CommandOptionSchema = z.object({
  flag: z.string().min(1),
  description: z.string().min(1),
});

export const CommandExampleSchema = z.object({
  title: z.string().min(1),
  command: z.string().min(1),
  explanation: z.string().min(1),
});

export const CommandErrorSchema = z.object({
  error: z.string().min(1),
  cause: z.string().min(1),
  solution: z.string().min(1),
});

export const GeneratedCommandSchema = z.object({
  name: z.string().min(1),
  synopsis: z.string().min(1),
  description: z.string().min(20),
  category: z.enum(CATEGORIES),
  aix_versions: z.array(z.string()).default(["7.2", "7.3"]),
  options: z.array(CommandOptionSchema).default([]),
  examples: z.array(CommandExampleSchema).min(1),
  related_commands: z.array(z.string()).default([]),
  common_errors: z.array(CommandErrorSchema).default([]),
  tips: z.string().default(""),
  see_also: z.array(z.string()).default([]),
  danger_level: z.enum(["safe", "caution", "dangerous"]).default("safe"),
  requires_root: z.boolean().default(false),
});

export type GeneratedCommand = z.infer<typeof GeneratedCommandSchema>;

export const CommandListEntrySchema = z.object({
  name: z.string().min(1),
  category: z.enum(CATEGORIES),
  description_hint: z.string().optional(),
});

export type CommandListEntry = z.infer<typeof CommandListEntrySchema>;

export const BatchResultSchema = z.object({
  category: z.enum(CATEGORIES),
  generated_at: z.string(),
  commands: z.array(GeneratedCommandSchema),
});

export type BatchResult = z.infer<typeof BatchResultSchema>;
