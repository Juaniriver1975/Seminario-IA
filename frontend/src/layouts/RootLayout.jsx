import { useState, useEffect } from "react"
import { Outlet, NavLink, Link, useNavigate, useParams } from "react-router"
import { Car, MessageSquare, PlusCircle, Trash2 } from "lucide-react"
import { getSessions, createSession, deleteSession } from "@/lib/api"
import { Button } from "@/components/ui/button"
import { ScrollArea } from "@/components/ui/scroll-area"

export default function RootLayout() {
  const [sessions, setSessions] = useState([])
  const [isLoading, setIsLoading] = useState(true)
  const navigate = useNavigate()
  const { sessionId: activeSessionId } = useParams()

  const fetchSessions = async () => {
    try {
      setIsLoading(true)
      const data = await getSessions()
      setSessions(data)
    } catch (error) {
      console.error("Error fetching sessions:", error)
    } finally {
      setIsLoading(false)
    }
  }

  useEffect(() => {
    fetchSessions()
  }, [])

  const handleCreateSession = async () => {
    try {
      const newSession = await createSession()
      setSessions([newSession, ...sessions])
      navigate(`/sessions/${newSession.id}`)
    } catch (error) {
      console.error("Error creating session:", error)
    }
  }

  const handleDeleteSession = async (e, id) => {
    e.preventDefault()
    e.stopPropagation()
    try {
      await deleteSession(id)
      setSessions(sessions.filter(s => s.id !== id))
      if (activeSessionId === String(id)) {
        navigate("/")
      }
    } catch (error) {
      console.error("Error deleting session:", error)
    }
  }

  return (
    <div className="flex h-screen bg-background overflow-hidden font-sans text-foreground">
      {/* Sidebar */}
      <aside className="w-72 border-r bg-muted/20 flex flex-col hidden md:flex transition-all duration-300">
        <div className="p-6 flex items-center gap-3">
          <div className="size-10 rounded-xl bg-primary flex items-center justify-center shadow-lg shadow-primary/20">
            <Car className="size-6 text-primary-foreground" />
          </div>
          <div>
            <h1 className="font-extrabold text-xl tracking-tight leading-none text-primary">Autos AI</h1>
            <p className="text-[10px] uppercase tracking-widest text-muted-foreground mt-1 font-bold">Analytics Engine</p>
          </div>
        </div>
        
        <div className="px-4 mb-4">
          <Button 
            onClick={handleCreateSession}
            className="w-full justify-start gap-2 shadow-sm rounded-xl h-11 transition-all hover:scale-[1.02] active:scale-[0.98]"
          >
            <PlusCircle className="size-4" />
            <span className="font-semibold">Nuevo Análisis</span>
          </Button>
        </div>

        <ScrollArea className="flex-1 px-4">
          <div className="space-y-4 py-2">
            <div>
              <div className="px-3 mb-2 text-[10px] font-bold text-muted-foreground uppercase tracking-widest">
                Historial de Consultas
              </div>
              
              <div className="space-y-1">
                {isLoading ? (
                  <div className="px-3 py-2 text-xs text-muted-foreground italic animate-pulse">Cargando sesiones...</div>
                ) : sessions.length === 0 ? (
                  <div className="px-3 py-8 text-center flex flex-col items-center gap-2">
                    <MessageSquare className="size-8 text-muted-foreground/20" />
                    <span className="text-xs text-muted-foreground">Sin historial</span>
                  </div>
                ) : (
                  sessions.map(session => (
                    <NavLink 
                      key={session.id}
                      to={`/sessions/${session.id}`} 
                      className={({ isActive }) => 
                        `group flex items-center justify-between gap-2 p-3 rounded-xl transition-all duration-200 text-sm ${
                          isActive 
                            ? "bg-primary text-primary-foreground shadow-md shadow-primary/10" 
                            : "text-muted-foreground hover:bg-muted hover:text-foreground"
                        }`
                      }
                    >
                      <div className="flex items-center gap-3 truncate">
                        <MessageSquare className={`size-4 shrink-0 ${activeSessionId === String(session.id) ? "text-primary-foreground" : "text-primary/60"}`} />
                        <span className="truncate font-medium">{session.title}</span>
                      </div>
                      <button 
                        onClick={(e) => handleDeleteSession(e, session.id)}
                        className={`p-1 rounded-md transition-all ${
                          activeSessionId === String(session.id)
                            ? "hover:bg-primary-foreground/20 text-primary-foreground/60 hover:text-primary-foreground"
                            : "opacity-0 group-hover:opacity-100 hover:bg-destructive/10 text-muted-foreground hover:text-destructive"
                        }`}
                        title="Eliminar sesión"
                      >
                        <Trash2 className="size-3" />
                      </button>
                    </NavLink>
                  ))
                )}
              </div>
            </div>
          </div>
        </ScrollArea>
        
        <div className="p-6 border-t bg-muted/10">
          <div className="flex items-center justify-between mb-4">
            <span className="text-[10px] font-medium text-muted-foreground">v0.1.5 - Pro Edition</span>
            <Badge variant="outline" className="text-[9px] px-1.5 py-0 h-4 border-primary/20 text-primary bg-primary/5">STABLE</Badge>
          </div>
          <div className="p-3 rounded-lg bg-card border border-border/50 text-[10px] text-muted-foreground leading-relaxed">
            Especializado en mercado 0km y marcas emergentes de Argentina.
          </div>
        </div>
      </aside>

      {/* Main Content */}
      <main className="flex-1 flex flex-col relative overflow-hidden">
        <Outlet context={{ fetchSessions }} />
      </main>
    </div>
  )
}

// Helper for Badge in Layout since it was used but not imported
function Badge({ children, variant, className }) {
  const variants = {
    outline: "border text-foreground"
  }
  return (
    <span className={`inline-flex items-center rounded-full px-2.5 py-0.5 text-xs font-semibold transition-colors focus:outline-none focus:ring-2 focus:ring-ring focus:ring-offset-2 ${variants[variant]} ${className}`}>
      {children}
    </span>
  )
}
