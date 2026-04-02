import { createFileRoute, Link } from '@tanstack/react-router'
import { useStore } from '../store/useStore'

export const Route = createFileRoute('/')({
  component: Index,
})

function Index() {
  const count = useStore((state) => state.count)
  const increment = useStore((state) => state.increment)
  const decrement = useStore((state) => state.decrement)

  return (
    <div className="p-8 mt-10 max-w-2xl mx-auto bg-white rounded-2xl shadow-xl border border-slate-100 flex flex-col items-center">
      <div className="text-center mb-8">
        <h1 className="text-4xl font-extrabold text-slate-900 tracking-tight mb-4">
          Hello World
        </h1>
        <p className="text-lg text-slate-600">
          This is a modern React stack featuring Zustand, Tailwind CSS, and TanStack Router.
        </p>
      </div>

      <div className="bg-slate-50 p-6 rounded-xl w-full border border-slate-100">
        <h2 className="text-sm font-semibold text-slate-500 uppercase tracking-wider mb-4 text-center">
          Zustand Global State
        </h2>
        <div className="flex items-center justify-center gap-6">
          <button
            onClick={decrement}
            className="w-12 h-12 flex items-center justify-center rounded-full bg-white text-slate-700 font-bold text-xl shadow-sm border border-slate-200 hover:bg-slate-100 hover:scale-105 active:scale-95 transition-all"
          >
            -
          </button>
          <Link to="/dashboard" className="[&.active]:font-semibold [&.active]:text-blue-600 text-slate-600 hover:text-blue-600 transition-colors">
            Dashboard
          </Link>
          <Link 
            to="/home/profile/me/$accountId" 
            params={{ accountId: 'Dante-Master-001' }}
            className="[&.active]:font-semibold [&.active]:text-blue-600 text-slate-600 hover:text-blue-600 transition-colors"
          >
            My Profile
          </Link>
          <div className="text-4xl font-black text-indigo-600 tabular-nums w-16 text-center">
            {count}
          </div>
          <button
            onClick={increment}
            className="w-12 h-12 flex items-center justify-center rounded-full bg-indigo-600 text-white font-bold text-xl shadow-md hover:bg-indigo-700 hover:scale-105 active:scale-95 transition-all"
          >
            +
          </button>
        </div>
      </div>

      <div className="mt-8">
        <Link 
          to="/home/profile/me/$accountId" 
          params={{ accountId: 'uuid-test-999' }}
          className="text-indigo-600 font-bold hover:underline"
        >
          View Demo Profile (Type-safe Link) →
        </Link>
      </div>
    </div>
  )
}
