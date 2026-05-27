import { Link } from "react-router"

export default function NotFound() {
  return (
    <div className="flex flex-col items-center justify-center h-full">
      <h1 className="text-4xl font-bold mb-4">404 - No Encontrado</h1>
      <p className="mb-4">Lo sentimos, la página que buscas no existe.</p>
      <Link to="/" className="text-primary hover:underline">
        Volver al inicio
      </Link>
    </div>
  )
}
