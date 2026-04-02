import { createRootRouteWithContext, Link, Outlet } from '@tanstack/react-router'
import type { AuthState } from '../store/useAuth'

interface MyRouterContext {
  auth: AuthState
}

export const Route = createRootRouteWithContext<MyRouterContext>()({
  component: RootComponent,
})

function RootComponent() {
  return (
    <div className="min-h-screen flex flex-col bg-slate-50 text-slate-800">
      <header className="fixed w-full top-0 z-50 bg-white/80 backdrop-blur-md border-b border-slate-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center gap-6">
              <span className="text-xl font-bold bg-gradient-to-r from-blue-600 to-indigo-600 text-transparent bg-clip-text">
                Foundation
              </span>
              <nav className="flex gap-4">
                <Link to="/" className="[&.active]:font-semibold [&.active]:text-blue-600 text-slate-600 hover:text-blue-600 transition-colors">
                  Home
                </Link>
                <Link to="/dashboard" className="[&.active]:font-semibold [&.active]:text-blue-600 text-slate-600 hover:text-blue-600 transition-colors">
                  Dashboard
                </Link>
              </nav>
            </div>
          </div>
        </div>
      </header>

      <main className="flex-grow pt-20 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto w-full">
        <Outlet />
      </main>

      <footer className="py-6 border-t border-slate-200 text-center text-slate-500 text-sm">
        Built with React, TanStack Router, Zustand & TailwindCSS
      </footer>
    </div>
  )
}
