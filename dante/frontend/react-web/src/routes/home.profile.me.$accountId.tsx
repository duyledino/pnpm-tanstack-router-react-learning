import { createFileRoute } from '@tanstack/react-router'

export const Route = createFileRoute('/home/profile/me/$accountId')({
  component: MeProfile,
})

function MeProfile() {
  const { accountId } = Route.useParams()

  return (
    <div className="max-w-md mx-auto mt-20 p-8 bg-white shadow-2xl rounded-3xl border border-slate-100 animate-in fade-in slide-in-from-bottom-5 duration-500">
      <div className="flex flex-col items-center">
        <div className="w-24 h-24 bg-gradient-to-tr from-indigo-500 to-blue-500 rounded-full flex items-center justify-center text-3xl font-black text-white shadow-lg shadow-indigo-200 mb-6 border-4 border-white">
          {accountId.charAt(0).toUpperCase()}
        </div>
        
        <h1 className="text-2xl font-black text-slate-900 mb-1">User Profile</h1>
        <p className="text-slate-400 text-sm font-medium uppercase tracking-widest mb-8">Personal Account</p>
        
        <div className="w-full space-y-4">
          <div className="bg-slate-50 p-4 rounded-xl border border-slate-100">
            <span className="block text-[10px] font-bold text-slate-400 uppercase mb-1">Account UUID</span>
            <code className="text-xs text-indigo-600 font-mono break-all">{accountId}</code>
          </div>
          
          <div className="grid grid-cols-2 gap-4">
             <div className="bg-slate-50 p-4 rounded-xl border border-slate-100 text-center">
                <span className="block text-[10px] font-bold text-slate-400 uppercase mb-1">Posts</span>
                <span className="text-xl font-bold text-slate-700">128</span>
             </div>
             <div className="bg-slate-50 p-4 rounded-xl border border-slate-100 text-center">
                <span className="block text-[10px] font-bold text-slate-400 uppercase mb-1">Followers</span>
                <span className="text-xl font-bold text-slate-700">8.4k</span>
             </div>
          </div>
        </div>

        <button className="w-full mt-8 py-3 bg-slate-900 text-white font-bold rounded-2xl hover:bg-slate-800 transition active:scale-95 shadow-xl shadow-slate-900/10">
          Edit Profile
        </button>
      </div>
    </div>
  )
}
