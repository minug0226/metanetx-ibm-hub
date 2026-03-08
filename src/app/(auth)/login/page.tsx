"use client"

import { useState, type FormEvent } from "react"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"

export default function LoginPage() {
  const [email, setEmail] = useState("")
  const [password, setPassword] = useState("")

  const handleSubmit = (e: FormEvent) => {
    e.preventDefault()
    // TODO: Implement login with next-auth
  }

  return (
    <div className="w-full max-w-sm">
      <div className="rounded-lg border border-terminal-green/30 bg-card p-6 shadow-lg shadow-terminal-green/5">
        {/* Logo */}
        <div className="flex items-center justify-center gap-2 mb-6">
          <span className="font-mono text-2xl font-bold text-terminal-green">
            {"██"}
          </span>
          <span className="font-mono text-lg font-semibold text-foreground">
            MetanetX
          </span>
        </div>

        <p className="text-center text-sm text-muted-foreground mb-6">
          IBM/AIX 지식 플랫폼에 로그인
        </p>

        <form onSubmit={handleSubmit} className="space-y-4">
          <div className="space-y-2">
            <label
              htmlFor="email"
              className="block font-mono text-xs text-muted-foreground"
            >
              이메일
            </label>
            <Input
              id="email"
              type="email"
              placeholder="user@metanet.co.kr"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              required
              className="font-mono text-sm bg-background border-border focus:border-terminal-green focus:ring-terminal-green/20"
            />
          </div>

          <div className="space-y-2">
            <label
              htmlFor="password"
              className="block font-mono text-xs text-muted-foreground"
            >
              비밀번호
            </label>
            <Input
              id="password"
              type="password"
              placeholder="••••••••"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              required
              className="font-mono text-sm bg-background border-border focus:border-terminal-green focus:ring-terminal-green/20"
            />
          </div>

          <Button
            type="submit"
            className="w-full bg-terminal-green text-[#0a0e14] hover:bg-terminal-green/90 font-mono font-semibold"
          >
            로그인
          </Button>
        </form>

        <div className="mt-4 text-center">
          <p className="font-mono text-[0.65rem] text-muted-foreground">
            v0.1.0 | MetanetX IBM/AIX Knowledge Platform
          </p>
        </div>
      </div>
    </div>
  )
}
