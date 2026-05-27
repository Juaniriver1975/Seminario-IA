import { memo } from "react"
import { cn } from "@/lib/utils"
import { Avatar, AvatarFallback } from "@/components/ui/avatar"
import { User, Bot, AlertCircle } from "lucide-react"
import { Alert, AlertDescription, AlertTitle } from "@/components/ui/alert"

export const ChatBubble = memo(function ChatBubble({ role, content, className }) {
  const isUser = role === "user"
  const isError = typeof content === "string" && (content.startsWith("Error") || content.includes("Security validation failed"))

  return (
    <div className={cn(
      "flex gap-4 mb-8 transition-all duration-300 animate-in fade-in slide-in-from-bottom-2", 
      isUser ? "flex-row-reverse" : "flex-row", 
      className
    )}>
      <div className="flex flex-col items-center gap-2 shrink-0">
        <Avatar className={cn(
          "size-9 border-2 transition-transform hover:scale-110",
          isUser ? "border-primary/20" : "border-muted"
        )}>
          {isUser ? (
            <AvatarFallback className="bg-primary text-primary-foreground shadow-inner">
              <User size={18} strokeWidth={2.5} />
            </AvatarFallback>
          ) : (
            <AvatarFallback className={cn(
              "bg-white text-primary shadow-sm", 
              isError && "bg-destructive/10 text-destructive border-destructive/20"
            )}>
              <Bot size={18} strokeWidth={2.5} />
            </AvatarFallback>
          )}
        </Avatar>
      </div>
      
      <div className={cn(
        "flex flex-col gap-2 max-w-[80%] group",
        isUser ? "items-end" : "items-start"
      )}>
        <div className={cn(
          "relative px-5 py-3.5 rounded-2xl text-[14.5px] leading-relaxed shadow-sm transition-all duration-200",
          isUser 
            ? "bg-primary text-white rounded-tr-none shadow-primary/10 hover:shadow-md hover:shadow-primary/20" 
            : "bg-card text-foreground rounded-tl-none border border-border/60 hover:border-border hover:shadow-md"
        )}>
          {isError && !isUser ? (
            <div className="flex flex-col gap-3">
              <div className="flex items-center gap-2 text-destructive font-bold text-xs uppercase tracking-wider">
                <AlertCircle size={14} strokeWidth={3} />
                <span>Interrupción del Sistema</span>
              </div>
              <p className="text-muted-foreground text-[13px] italic bg-destructive/5 p-3 rounded-lg border border-destructive/10">
                {content}
              </p>
              <div className="text-[10px] text-muted-foreground/60">
                Por favor, verifica la conexión o reformula la consulta.
              </div>
            </div>
          ) : (
            <div className="font-normal">
              {content}
            </div>
          )}
        </div>
        
        <span className="text-[10px] font-bold text-muted-foreground/40 uppercase tracking-tighter px-1 opacity-0 group-hover:opacity-100 transition-opacity">
          {isUser ? "Tú" : "Autos AI Analytics"}
        </span>
      </div>
    </div>
  )
})
