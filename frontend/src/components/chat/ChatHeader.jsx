import { Badge } from "@/components/ui/badge"
import { Separator } from "@/components/ui/separator"
import { Car } from "lucide-react"

export function ChatHeader({ title }) {
  return (
    <header className="flex items-center justify-between px-8 py-5 border-b bg-white/80 backdrop-blur-xl sticky top-0 z-10 shadow-sm border-border/40">
      <div className="flex items-center gap-4">
        <div className="size-10 rounded-xl bg-primary/5 flex items-center justify-center text-primary border border-primary/10 shadow-inner">
          <Car size={20} strokeWidth={2.5} />
        </div>
        <div>
          <h2 className="text-[15px] font-bold text-primary tracking-tight leading-tight">
            {title || "Nueva Sesión de Análisis"}
          </h2>
          <div className="flex items-center gap-2 mt-1">
            <span className="relative flex h-2 w-2">
              <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-400 opacity-75"></span>
              <span className="relative inline-flex rounded-full h-2 w-2 bg-emerald-500"></span>
            </span>
            <p className="text-[11px] font-bold text-muted-foreground uppercase tracking-widest">Base de Datos Conectada</p>
          </div>
        </div>
      </div>
      <div className="flex items-center gap-3">
        <div className="hidden sm:flex flex-col items-end mr-2">
          <span className="text-[9px] font-black text-muted-foreground/40 uppercase tracking-tighter">Powered by</span>
          <span className="text-[10px] font-bold text-primary/80">Gemini 2.0 Flash</span>
        </div>
        <Badge variant="outline" className="text-[10px] font-mono px-2 py-0.5 rounded-lg border-primary/20 bg-primary/5 text-primary/70">
          PRO-ANALYST
        </Badge>
      </div>
    </header>
  )
}
