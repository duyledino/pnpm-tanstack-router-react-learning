import { createFileRoute, useNavigate, useRouter } from '@tanstack/react-router'

export const Route = createFileRoute('/login')({
  component: Login,
})

function Login() {
  const { auth } = Route.useRouteContext()
  const navigate = useNavigate()
  const router = useRouter()

  const handleLogin = async () => {
    // 1. Mutate Zustand Global Store
    auth.login("Dante_Admin")
    
    // 2. Invalidate the router completely so the `beforeLoad` functions re-check permissions
    await router.invalidate()
    
    // 3. Automatically push them back to the protected route smoothly!
    navigate({ to: '/dashboard' })
  }

  return (
    <div className="flex flex-col items-center p-8 bg-white shadow-xl shadow-slate-200/50 rounded-2xl border border-slate-100 max-w-sm mx-auto mt-20">
      <div className="w-16 h-16 bg-blue-100 text-blue-600 rounded-full flex items-center justify-center text-3xl mb-6">
        🔐
      </div>
      <h2 className="text-2xl font-black mb-2 text-slate-900">Login Required</h2>
      <p className="text-slate-500 text-center mb-8 font-medium">
        You hit a path protected by a `beforeLoad` interceptor. Validate your credentials to continue.
      </p>

      <button 
        onClick={handleLogin}
        className="w-full bg-slate-900 text-white py-3 px-4 rounded-xl font-bold shadow-lg shadow-slate-900/20 hover:scale-[1.02] active:scale-95 transition-all"
      >
        Authenticate
      </button>
    </div>
  )
}
