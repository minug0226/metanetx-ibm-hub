import type { Category } from "./schemas";

export function buildPrompt(commandNames: string[], category: Category): string {
  return `You are an expert IBM AIX system administrator writing documentation for a team of AIX engineers in Korea.

Generate comprehensive reference entries for the following AIX commands in the "${category}" category.

Commands to document: ${commandNames.join(", ")}

For each command, return a JSON object with this exact structure:
{
  "name": "command_name",
  "synopsis": "command syntax with common options (e.g., 'ls [-aAlbCcdFfghiklmnopqRrSsTtUuvWx1] [file ...]')",
  "description": "2-3 paragraph description in Korean explaining what the command does, when to use it, and important considerations",
  "category": "${category}",
  "aix_versions": ["7.2", "7.3"],
  "options": [
    { "flag": "-a", "description": "옵션 설명 (Korean)" }
  ],
  "examples": [
    {
      "title": "기본 사용법",
      "command": "actual command line example",
      "explanation": "설명 (Korean) - what this example does and when to use it"
    }
  ],
  "related_commands": ["related_cmd1", "related_cmd2"],
  "common_errors": [
    {
      "error": "actual error message or description",
      "cause": "원인 설명 (Korean)",
      "solution": "해결 방법 (Korean)"
    }
  ],
  "tips": "실무에서 자주 사용하는 팁과 주의사항 (Korean, 2-3 sentences)",
  "see_also": ["man page or IBM doc references"],
  "danger_level": "safe|caution|dangerous",
  "requires_root": true/false
}

IMPORTANT RULES:
1. All descriptions, explanations, and tips MUST be in Korean
2. synopsis should show the actual command syntax with options
3. Include at least 2-3 practical examples per command
4. Include at least 3-5 important options per command (if applicable)
5. danger_level: "safe" = read-only/harmless, "caution" = modifies system state, "dangerous" = can cause data loss or system failure
6. requires_root: true if the command typically needs root/sudo privileges
7. related_commands should only list real AIX commands
8. common_errors should reflect real error scenarios encountered in production

Return a JSON array containing all command objects:
[
  { command1 },
  { command2 },
  ...
]

Return ONLY the JSON array, no markdown code blocks, no additional text.`;
}
