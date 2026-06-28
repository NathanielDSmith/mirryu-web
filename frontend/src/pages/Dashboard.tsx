import { Link } from 'react-router-dom'

export default function Dashboard() {
  return (
    <div className="min-h-screen bg-[#0a0a0f] text-slate-200 flex items-center justify-center">
      <div className="text-center">
        <div className="text-4xl mb-4">◎</div>
        <h1 className="text-2xl font-semibold text-white mb-2">Dashboard coming soon</h1>
        <p className="text-slate-500 text-sm mb-8">This is where your career health will live.</p>
        <Link to="/" className="text-sm text-slate-400 hover:text-white transition-colors">
          ← Back to home
        </Link>
      </div>
    </div>
  )
}
