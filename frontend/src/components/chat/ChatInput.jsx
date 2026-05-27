import { useState } from "react"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { SendHorizonal } from "lucide-react"

export function ChatInput({ onSendMessage, isLoading }) {
  const [input, setInput] = useState("")

  const handleSubmit = (e) => {
    e.preventDefault()
    if (input.trim() && !isLoading) {
      onSendMessage(input.trim())
      setInput("")
    }
  }

  return (
    <div className="p-6 bg-gradient-to-t from-background via-background to-transparent">
      <form 
        onSubmit={handleSubmit} 
        className="max-w-4xl mx-auto flex items-end gap-3 p-2 bg-white rounded-2xl border border-border/60 shadow-xl shadow-primary/5 focus-within:border-primary/30 transition-all duration-300"
      >
        <div className="flex-1">
          <textarea
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === "Enter" && !e.shiftKey) {
                e.preventDefault()
                handleSubmit(e)
              }
            }}
            placeholder="Pregúntale a Autos AI sobre modelos, precios o comparativas..."
            rows={1}
            disabled={isLoading}
            className="w-full bg-transparent border-none focus:ring-0 resize-none py-3 px-4 text-[14.5px] leading-relaxed placeholder:text-muted-foreground/50 max-h-32 custom-scrollbar"
          />
        </div>
        <Button 
          type="submit" 
          size="icon" 
          disabled={!input.trim() || isLoading}
          className="size-11 rounded-xl shadow-md transition-all active:scale-95 disabled:opacity-30 mb-0.5"
        >
          <SendHorizonal className="size-5" />
          <span className="sr-only">Enviar mensaje</span>
        </Button>
      </form>
      <p className="text-[10px] text-center mt-3 text-muted-foreground/50 font-bold uppercase tracking-widest">
        Análisis de Datos con Inteligencia Artificial v0.1.5
      </p>
    </div>
  )
}
