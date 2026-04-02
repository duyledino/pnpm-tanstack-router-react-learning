import { createFileRoute } from '@tanstack/react-router'

export const Route = createFileRoute('/_authenticated/dashboard')({
  component: Dashboard,
})

function Dashboard() {
  return (
    <div className="space-y-4">
      <h3 className="text-2xl font-black text-slate-900">Dashboard Control Panel</h3>
      <p className="text-slate-600">
        You successfully navigated past the `beforeLoad` interceptor! This content is heavily
        protected by TanStack Router context validation.
      </p>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mt-8">
        {[1, 2, 3].map((i) => (
          <div key={i} className="h-32 bg-white rounded-xl shadow-sm border border-slate-200 p-4">
            <h4 className="font-bold text-slate-700">Metric {i}</h4>
            <div className="text-3xl font-black text-indigo-600 mt-2">
              +{Math.floor(Math.random() * 100)}%
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
