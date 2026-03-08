import {
  Terminal,
  AlertTriangle,
  BookOpen,
  Code2,
  History,
  MessageSquare,
} from "lucide-react"

export interface NavItem {
  readonly label: string
  readonly href: string
  readonly icon: typeof Terminal
}

export interface NavSection {
  readonly title: string
  readonly items: readonly NavItem[]
}

export const NAV_SECTIONS: readonly NavSection[] = [
  {
    title: "REFERENCE",
    items: [
      { label: "Commands", href: "/commands", icon: Terminal },
      { label: "errpt", href: "/errpt", icon: AlertTriangle },
    ],
  },
  {
    title: "OPERATE",
    items: [
      { label: "Runbooks", href: "/runbooks", icon: BookOpen },
      { label: "Scripts", href: "/scripts", icon: Code2 },
      { label: "\ubcc0\uacbd\uc774\ub825", href: "/changelog", icon: History },
    ],
  },
  {
    title: "LEARN",
    items: [
      { label: "Chat AI", href: "/chat", icon: MessageSquare },
    ],
  },
] as const

export const MOBILE_NAV_ITEMS: readonly NavItem[] = [
  { label: "Commands", href: "/commands", icon: Terminal },
  { label: "errpt", href: "/errpt", icon: AlertTriangle },
  { label: "Runbooks", href: "/runbooks", icon: BookOpen },
  { label: "Chat", href: "/chat", icon: MessageSquare },
] as const
