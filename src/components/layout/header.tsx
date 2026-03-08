"use client"

import { useTheme } from "next-themes"
import { Moon, Sun, Search, Menu } from "lucide-react"
import { Button } from "@/components/ui/button"

interface HeaderProps {
  readonly onOpenCommandPalette: () => void
  readonly onOpenMobileMenu: () => void
}

export function Header({ onOpenCommandPalette, onOpenMobileMenu }: HeaderProps) {
  const { theme, setTheme } = useTheme()

  return (
    <header className="sticky top-0 z-40 flex h-14 items-center gap-3 border-b border-border bg-background/80 backdrop-blur-sm px-4">
      {/* Mobile hamburger */}
      <Button
        variant="ghost"
        size="icon-sm"
        className="md:hidden"
        onClick={onOpenMobileMenu}
      >
        <Menu className="size-5" />
        <span className="sr-only">메뉴 열기</span>
      </Button>

      {/* Search trigger */}
      <button
        type="button"
        onClick={onOpenCommandPalette}
        className="flex flex-1 max-w-md items-center gap-2 rounded-md border border-border bg-muted/50 px-3 py-1.5 text-sm text-muted-foreground transition-colors hover:border-terminal-green/50 hover:text-foreground"
      >
        <Search className="size-3.5 shrink-0" />
        <span className="font-mono text-xs hidden sm:inline">Ctrl+K</span>
        <span className="text-xs truncate">빠른 검색...</span>
      </button>

      <div className="ml-auto flex items-center gap-1">
        {/* Theme toggle */}
        <Button
          variant="ghost"
          size="icon-sm"
          onClick={() => setTheme(theme === "dark" ? "light" : "dark")}
        >
          <Sun className="size-4 rotate-0 scale-100 transition-transform dark:-rotate-90 dark:scale-0" />
          <Moon className="absolute size-4 rotate-90 scale-0 transition-transform dark:rotate-0 dark:scale-100" />
          <span className="sr-only">테마 전환</span>
        </Button>

        {/* User avatar placeholder */}
        <Button variant="ghost" size="icon-sm">
          <div className="size-6 rounded-full bg-terminal-green/20 border border-terminal-green/30 flex items-center justify-center">
            <span className="font-mono text-[0.6rem] text-terminal-green font-bold">U</span>
          </div>
        </Button>
      </div>
    </header>
  )
}
