import { Terminal, AlertTriangle, BookOpen, Code2, Search, Clock, Star, Activity } from "lucide-react"

function StatCard({
  label,
  value,
  icon: Icon,
}: {
  readonly label: string
  readonly value: string
  readonly icon: typeof Terminal
}) {
  return (
    <div className="rounded-lg border border-border bg-card p-4 transition-colors hover:border-terminal-green/30">
      <div className="flex items-center justify-between">
        <p className="text-sm text-muted-foreground">{label}</p>
        <Icon className="size-4 text-muted-foreground" />
      </div>
      <p className="mt-2 font-mono text-2xl font-bold text-foreground">{value}</p>
    </div>
  )
}

function SectionHeader({
  icon: Icon,
  title,
}: {
  readonly icon: typeof Clock
  readonly title: string
}) {
  return (
    <div className="flex items-center gap-2 mb-3">
      <Icon className="size-4 text-terminal-green" />
      <h2 className="font-mono text-sm font-semibold text-foreground">{title}</h2>
    </div>
  )
}

function PlaceholderList({ message }: { readonly message: string }) {
  return (
    <div className="rounded-lg border border-border bg-card p-6 text-center">
      <p className="text-sm text-muted-foreground">{message}</p>
    </div>
  )
}

export default function DashboardPage() {
  return (
    <div className="space-y-8 max-w-5xl">
      {/* Greeting */}
      <div>
        <h1 className="text-xl font-semibold text-foreground">
          안녕하세요, <span className="text-terminal-green">사용자</span>님
        </h1>
        <p className="mt-1 text-sm text-muted-foreground">
          IBM/AIX 지식 플랫폼에 오신 것을 환영합니다.
        </p>
      </div>

      {/* Terminal search bar */}
      <div className="terminal-block flex items-center gap-2 cursor-pointer hover:border-terminal-green/30 transition-colors">
        <Search className="size-4 text-muted-foreground shrink-0" />
        <span className="text-muted-foreground">커맨드, 에러코드, 런북을 검색하세요...</span>
      </div>

      {/* Stats */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
        <StatCard label="커맨드 수" value="--" icon={Terminal} />
        <StatCard label="에러코드 수" value="--" icon={AlertTriangle} />
        <StatCard label="런북 수" value="--" icon={BookOpen} />
        <StatCard label="스크립트 수" value="--" icon={Code2} />
      </div>

      {/* Content sections */}
      <div className="grid md:grid-cols-2 gap-6">
        {/* Recent items */}
        <div>
          <SectionHeader icon={Clock} title="최근 항목" />
          <PlaceholderList message="최근 조회한 항목이 없습니다." />
        </div>

        {/* Favorites */}
        <div>
          <SectionHeader icon={Star} title="즐겨찾기" />
          <PlaceholderList message="즐겨찾기한 항목이 없습니다." />
        </div>
      </div>

      {/* Team activity */}
      <div>
        <SectionHeader icon={Activity} title="팀 활동" />
        <PlaceholderList message="최근 팀 활동이 없습니다." />
      </div>
    </div>
  )
}
