"use client"

import { useEffect, useCallback } from "react"
import { Command } from "cmdk"
import { useRouter } from "next/navigation"
import {
  Terminal,
  AlertTriangle,
  BookOpen,
  Search,
} from "lucide-react"

interface CommandPaletteProps {
  readonly open: boolean
  readonly onOpenChange: (open: boolean) => void
}

const COMMAND_ITEMS = [
  {
    group: "COMMANDS",
    items: [
      { label: "lsdev - 장치 목록 조회", href: "/commands/lsdev", icon: Terminal },
      { label: "lspv - 물리 볼륨 조회", href: "/commands/lspv", icon: Terminal },
      { label: "lsvg - 볼륨 그룹 조회", href: "/commands/lsvg", icon: Terminal },
      { label: "errpt - 에러 리포트", href: "/commands/errpt", icon: Terminal },
    ],
  },
  {
    group: "ERRPT",
    items: [
      { label: "DISK_ERR - 디스크 오류", href: "/errpt/DISK_ERR", icon: AlertTriangle },
      { label: "ADAPTER_ERR - 어댑터 오류", href: "/errpt/ADAPTER_ERR", icon: AlertTriangle },
      { label: "MEM_ERR - 메모리 오류", href: "/errpt/MEM_ERR", icon: AlertTriangle },
    ],
  },
  {
    group: "RUNBOOKS",
    items: [
      { label: "디스크 교체 절차", href: "/runbooks/disk-replacement", icon: BookOpen },
      { label: "시스템 점검 체크리스트", href: "/runbooks/health-check", icon: BookOpen },
      { label: "백업 복구 절차", href: "/runbooks/backup-restore", icon: BookOpen },
    ],
  },
] as const

export function CommandPalette({ open, onOpenChange }: CommandPaletteProps) {
  const router = useRouter()

  const handleKeyDown = useCallback(
    (e: KeyboardEvent) => {
      if ((e.ctrlKey || e.metaKey) && e.key === "k") {
        e.preventDefault()
        onOpenChange(!open)
      }
    },
    [open, onOpenChange]
  )

  useEffect(() => {
    document.addEventListener("keydown", handleKeyDown)
    return () => document.removeEventListener("keydown", handleKeyDown)
  }, [handleKeyDown])

  const handleSelect = (href: string) => {
    onOpenChange(false)
    router.push(href)
  }

  if (!open) return null

  return (
    <div className="fixed inset-0 z-50">
      {/* Backdrop */}
      <div
        className="fixed inset-0 bg-black/60 backdrop-blur-sm"
        onClick={() => onOpenChange(false)}
        onKeyDown={(e) => {
          if (e.key === "Escape") onOpenChange(false)
        }}
        role="button"
        tabIndex={-1}
        aria-label="닫기"
      />

      {/* Command dialog */}
      <div className="fixed left-1/2 top-[20%] w-full max-w-lg -translate-x-1/2">
        <Command
          className="rounded-lg border border-border bg-popover shadow-2xl shadow-black/50 overflow-hidden"
          onKeyDown={(e: React.KeyboardEvent) => {
            if (e.key === "Escape") onOpenChange(false)
          }}
        >
          <div className="flex items-center border-b border-border px-3">
            <Search className="size-4 text-muted-foreground shrink-0" />
            <Command.Input
              placeholder="커맨드, 에러코드, 런북을 검색하세요..."
              className="flex h-11 w-full bg-transparent py-3 pl-2 text-sm text-foreground placeholder:text-muted-foreground outline-none disabled:cursor-not-allowed disabled:opacity-50"
            />
          </div>

          <Command.List className="max-h-80 overflow-y-auto p-2">
            <Command.Empty className="py-6 text-center text-sm text-muted-foreground">
              검색 결과가 없습니다.
            </Command.Empty>

            {COMMAND_ITEMS.map((group) => (
              <Command.Group
                key={group.group}
                heading={group.group}
                className="[&_[cmdk-group-heading]]:px-2 [&_[cmdk-group-heading]]:py-1.5"
              >
                {group.items.map((item) => {
                  const Icon = item.icon
                  return (
                    <Command.Item
                      key={item.href}
                      value={item.label}
                      onSelect={() => handleSelect(item.href)}
                      className="flex cursor-pointer items-center gap-2.5 rounded-md px-2 py-2 text-sm text-foreground transition-colors data-[selected=true]:bg-accent data-[selected=true]:text-terminal-green"
                    >
                      <Icon className="size-4 shrink-0 text-muted-foreground" />
                      <span className="font-mono text-xs">{item.label}</span>
                    </Command.Item>
                  )
                })}
              </Command.Group>
            ))}
          </Command.List>

          <div className="flex items-center justify-between border-t border-border px-3 py-2 text-[0.65rem] font-mono text-muted-foreground">
            <div className="flex items-center gap-3">
              <span>
                <kbd className="rounded border border-border bg-muted px-1 py-0.5">↑↓</kbd> 이동
              </span>
              <span>
                <kbd className="rounded border border-border bg-muted px-1 py-0.5">↵</kbd> 선택
              </span>
            </div>
            <span>
              <kbd className="rounded border border-border bg-muted px-1 py-0.5">Esc</kbd> 닫기
            </span>
          </div>
        </Command>
      </div>
    </div>
  )
}
