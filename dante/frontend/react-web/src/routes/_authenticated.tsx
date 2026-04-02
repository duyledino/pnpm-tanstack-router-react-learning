import { createFileRoute, redirect, Outlet, useRouter } from '@tanstack/react-router'

// Notice the underscore prefix. This creates a "Pathless Layout Route".
// It applies logic/UI to all child routes without adding to the URL path.
export const Route = createFileRoute('/_authenticated')({
  // This hook runs BEFORE the route or any children try to load
  beforeLoad: ({ context, location }) => {
    // If our globally injected auth context is false, throw a redirection!
    if (!context.auth.isAuthenticated) {
      throw redirect({
        to: '/login',
        // Optional: you can pass search params so you know where they were trying to go
        search: {
          redirect: location.href,
        },
      })
    }
  },
  component: AuthenticatedLayout,
})

function AuthenticatedLayout() {
  const router = useRouter()
  // Extract our injected context inside the component
  const auth = Route.useRouteContext().auth

  const handleLogout = () => {
    auth.logout()
    // Force the router to re-evaluate after logging out
    router.invalidate() 
  }

  return (
    <div className="p-4 border-2 border-indigo-200 bg-indigo-50/50 rounded-2xl mb-4">
      <div className="flex justify-between items-center mb-6 border-b border-indigo-100 pb-4">
        <h2 className="text-xl font-bold text-indigo-800 flex items-center gap-2">
          <span>🔒</span> Protected Workspace
        </h2>
        <div className="flex items-center gap-4">
          <span className="text-sm text-slate-500">Logged in as <span className="font-bold text-slate-700">{auth.user}</span></span>
          <button 
            onClick={handleLogout}
            className="text-sm px-3 py-1 bg-white border border-slate-200 shadow-sm rounded-md hover:bg-slate-50 text-slate-600 font-semibold transition"
          >
            Logout
          </button>
        </div>
      </div>
      
      {/* This Outlet is where the protected pages (like Dashboard) will render */}
      <Outlet />
    </div>
  )
}
