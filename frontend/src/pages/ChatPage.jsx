import { useState, useRef, useEffect } from "react"
import { useParams, Link } from "react-router"
import { ScrollArea } from "@/components/ui/scroll-area"
import { ChatBubble } from "@/components/chat/ChatBubble"
import { ChatInput } from "@/components/chat/ChatInput"
import { ChatHeader } from "@/components/chat/ChatHeader"
import { Skeleton } from "@/components/ui/skeleton"
import { getSession, sendMessage } from "@/lib/api"
import MarkdownRenderer from "@/components/chat/MarkdownRenderer"

export default function ChatPage() {
  const { sessionId } = useParams()
  const [session, setSession] = useState(null)
  const [messages, setMessages] = useState([])
  const [isLoading, setIsLoading] = useState(false)
  const [isFetching, setIsFetching] = useState(true)
  const [error, setError] = useState(null)
  const scrollEndRef = useRef(null)

  // Fetch session history
  useEffect(() => {
    const fetchHistory = async () => {
      try {
        setIsFetching(true)
        setError(null)
        const data = await getSession(sessionId)
        setSession(data)
        setMessages(data.messages || [])
      } catch (err) {
        console.error("Error fetching session:", err)
        setError("No se pudo cargar el historial de la sesión.")
      } finally {
        setIsFetching(false)
      }
    }

    if (sessionId) {
      fetchHistory()
    }
  }, [sessionId])

  const handleSendMessage = async (content) => {
    // Add user message optimistically
    const userMessage = { role: "user", content, id: Date.now() }
    setMessages(prev => [...prev, userMessage])
    
    setIsLoading(true)
    try {
      const assistantMessage = await sendMessage(sessionId, content)
      setMessages(prev => [...prev, assistantMessage])
    } catch (err) {
      console.error("Error sending message:", err)
      alert("Hubo un error al procesar tu consulta. Por favor intenta de nuevo.")
    } finally {
      setIsLoading(false)
    }
  }

  // Auto-scroll to bottom
  useEffect(() => {
    scrollEndRef.current?.scrollIntoView({ behavior: "smooth" })
  }, [messages, isLoading])

  if (isFetching) {
    return (
      <div className="flex flex-col h-full bg-background p-8 space-y-4">
        <Skeleton className="h-12 w-full" />
        <Skeleton className="h-64 w-full" />
        <Skeleton className="h-20 w-full" />
      </div>
    )
  }

  if (error) {
    return (
      <div className="flex flex-col items-center justify-center h-full p-6 text-center">
        <p className="text-destructive mb-4">{error}</p>
        <Link to="/" className="text-primary hover:underline font-medium">
          Volver al inicio
        </Link>
      </div>
    )
  }

  return (
    <div className="flex flex-col h-full bg-background overflow-hidden">
      <ChatHeader title={session?.title} />
      
      <div className="flex-1 overflow-y-auto p-4 custom-scrollbar">
        <div className="max-w-4xl mx-auto py-4">
          {messages.length === 0 && (
            <div className="text-center py-20 text-muted-foreground">
              <p>No hay mensajes en esta sesión.</p>
              <p className="text-sm">Escribe algo para comenzar el análisis.</p>
            </div>
          )}
          
          {messages.map((msg, i) => (
            <ChatBubble 
              key={msg.id || i} 
              role={msg.role} 
              content={<MarkdownRenderer content={msg.content} />} 
            />
          ))}
          
          {isLoading && (
            <div className="flex gap-3 mb-4">
              <Skeleton className="size-8 rounded-full shrink-0" />
              <div className="space-y-2 max-w-[80%]">
                <Skeleton className="h-4 w-[250px]" />
                <Skeleton className="h-4 w-[200px]" />
                <Skeleton className="h-20 w-[300px]" />
              </div>
            </div>
          )}
          <div ref={scrollEndRef} />
        </div>
      </div>
      
      <div className="max-w-4xl mx-auto w-full border-t">
        <ChatInput onSendMessage={handleSendMessage} isLoading={isLoading} />
      </div>
    </div>
  )
}
