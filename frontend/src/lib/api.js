const API_BASE_URL = "http://localhost:8000/api"

export async function getSessions() {
  const response = await fetch(`${API_BASE_URL}/sessions/`)
  if (!response.ok) throw new Error("Failed to fetch sessions")
  return response.json()
}

export async function getSession(id) {
  const response = await fetch(`${API_BASE_URL}/sessions/${id}`)
  if (!response.ok) throw new Error("Failed to fetch session")
  return response.json()
}

export async function createSession(title = "Nueva Conversación") {
  const response = await fetch(`${API_BASE_URL}/sessions/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ title }),
  })
  if (!response.ok) throw new Error("Failed to create session")
  return response.json()
}

export async function deleteSession(id) {
  const response = await fetch(`${API_BASE_URL}/sessions/${id}`, {
    method: "DELETE",
  })
  if (!response.ok) throw new Error("Failed to delete session")
  return true
}

export async function sendMessage(sessionId, content) {
  const response = await fetch(`${API_BASE_URL}/sessions/${sessionId}/chat`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ role: "user", content }),
  })
  if (!response.ok) throw new Error("Failed to send message")
  return response.json()
}
