import { useOutletContext, useNavigate } from "react-router"
import { Button } from "@/components/ui/button"
import { Car, BarChart3, Database, Languages, ShieldCheck, Zap, Search, TrendingUp } from "lucide-react"
import { createSession } from "@/lib/api"

export default function WelcomePage() {
  const { fetchSessions } = useOutletContext()
  const navigate = useNavigate()

  const handleStartChat = async (title = "Nueva Conversación") => {
    try {
      const session = await createSession(title)
      await fetchSessions()
      navigate(`/sessions/${session.id}`)
    } catch (error) {
      console.error("Error starting chat:", error)
    }
  }

  const features = [
    { icon: <Database className="size-5" />, title: "Datos Reales", desc: "Consultas en tiempo real sobre PostgreSQL." },
    { icon: <BarChart3 className="size-5" />, title: "Análisis Técnico", desc: "Compara precios, años y segmentos." },
    { icon: <Languages className="size-5" />, title: "Multilingüe", desc: "Habla en Español o Inglés fluidamente." },
    { icon: <ShieldCheck className="size-5" />, title: "Búsqueda Segura", desc: "Motor SQL protegido de solo lectura." }
  ]

  return (
    <div className="flex-1 flex flex-col items-center justify-center p-6 bg-gradient-to-b from-white to-muted/20 overflow-y-auto">
      <div className="max-w-4xl w-full text-center space-y-12 animate-in fade-in zoom-in-95 duration-700 py-12">
        
        {/* Hero Section */}
        <div className="space-y-6">
          <div className="mx-auto size-20 rounded-3xl bg-primary flex items-center justify-center shadow-2xl shadow-primary/30 rotate-3 hover:rotate-0 transition-transform duration-500">
            <Car className="size-12 text-primary-foreground" strokeWidth={2.5} />
          </div>
          <div className="space-y-2">
            <h1 className="text-5xl font-black tracking-tight text-primary sm:text-6xl">
              Autos AI <span className="text-primary/40">Analytics</span>
            </h1>
            <p className="text-lg text-muted-foreground font-medium max-w-xl mx-auto leading-relaxed">
              Tu analista experto en el mercado automotriz argentino. 
              Cruza datos de precios y modelos en segundos.
            </p>
          </div>
          <Button 
            onClick={() => handleStartChat()} 
            size="lg" 
            className="h-14 px-10 rounded-2xl text-lg font-bold shadow-xl shadow-primary/20 hover:scale-105 active:scale-95 transition-all"
          >
            <Zap className="mr-2 size-5 fill-current" />
            Empezar Análisis
          </Button>
        </div>

        {/* Feature Grid */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 text-left">
          {features.map((f, i) => (
            <div key={i} className="p-5 rounded-2xl bg-white border border-border/50 shadow-sm hover:shadow-md transition-all group hover:-translate-y-1">
              <div className="size-10 rounded-xl bg-primary/5 flex items-center justify-center text-primary mb-3 group-hover:bg-primary group-hover:text-primary-foreground transition-colors font-bold">
                {f.icon}
              </div>
              <h3 className="font-bold text-[13px] text-primary mb-1 tracking-tight">{f.title}</h3>
              <p className="text-[11px] text-muted-foreground leading-relaxed font-medium">{f.desc}</p>
            </div>
          ))}
        </div>

        {/* Suggestions / Quick Starts */}
        <div className="space-y-4 pt-4">
          <h3 className="text-[10px] font-bold text-muted-foreground uppercase tracking-[0.25em]">Sugerencias Rápidas</h3>
          <div className="flex flex-wrap justify-center gap-2">
            {[
              { t: "BYD vs Toyota", i: <Car className="size-3" /> },
              { t: "SUVs más baratos", i: <TrendingUp className="size-3" /> },
              { t: "Pickups 2026", i: <Search className="size-3" /> }
            ].map((s, i) => (
              <button
                key={i}
                onClick={() => handleStartChat(s.t)}
                className="flex items-center gap-2 px-4 py-2 rounded-full bg-white border border-border shadow-sm text-xs font-bold text-primary/70 hover:border-primary/30 hover:text-primary transition-all active:scale-95"
              >
                {s.i}
                {s.t}
              </button>
            ))}
          </div>
        </div>

        {/* Bottom Note */}
        <div className="pt-8">
          <p className="text-[10px] font-bold text-muted-foreground/40 uppercase tracking-[0.2em]">
            Enterprise Grade Automotive Intelligence v0.1.5
          </p>
        </div>
      </div>
    </div>
  )
}
