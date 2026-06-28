import { Link } from 'react-router-dom'

const features = [
  {
    icon: '◎',
    title: 'Skill Radar',
    description: 'See your skill coverage across nine domains at a glance. Spot gaps before they become problems.',
  },
  {
    icon: '⟳',
    title: 'Freshness Tracking',
    description: "Know which skills you haven't touched in months. Stay sharp or consciously retire what you don't need.",
  },
  {
    icon: '◈',
    title: 'Certification Monitor',
    description: 'Track expiry dates across all your certs. Get warned before something lapses.',
  },
  {
    icon: '↗',
    title: 'Market Alignment',
    description: 'See how your current skills line up with what the market actually wants right now.',
  },
  {
    icon: '⚠',
    title: 'Diversification Warnings',
    description: "If you're 80% invested in one technology, you'll know. Single points of failure, surfaced early.",
  },
  {
    icon: '◉',
    title: 'Career Health Score',
    description: 'One number that tells you how well-positioned you are. Updated every time your profile changes.',
  },
]

export default function Landing() {
  return (
    <div className="min-h-screen bg-[#0a0a0f] text-slate-200">

      {/* Nav */}
      <nav className="flex items-center justify-between px-8 py-5 border-b border-white/5">
        <span className="text-white font-semibold text-lg tracking-tight">Mirryu</span>
        <div className="flex items-center gap-6">
          <a href="#features" className="text-sm text-slate-400 hover:text-white transition-colors">Features</a>
          <Link
            to="/login"
            className="text-sm bg-white text-black px-4 py-2 rounded-lg font-medium hover:bg-slate-100 transition-colors"
          >
            Sign in
          </Link>
        </div>
      </nav>

      {/* Hero */}
      <section className="flex flex-col items-center text-center px-6 pt-28 pb-24">
        <div className="inline-flex items-center gap-2 bg-white/5 border border-white/10 rounded-full px-4 py-1.5 text-xs text-slate-400 mb-8">
          <span className="w-1.5 h-1.5 rounded-full bg-emerald-400 inline-block"></span>
          Early access
        </div>

        <h1 className="text-5xl sm:text-6xl font-semibold text-white tracking-tight max-w-3xl leading-tight">
          Your career,{' '}
          <span className="text-transparent bg-clip-text bg-gradient-to-r from-violet-400 to-indigo-400">
            reflected back at you
          </span>
        </h1>

        <p className="mt-6 text-lg text-slate-400 max-w-xl leading-relaxed">
          Most engineers are heads down building things and not watching the bigger picture.
          Skills go stale. Certs expire. Markets shift. Mirryu keeps you honest.
        </p>

        <div className="flex items-center gap-4 mt-10">
          <Link
            to="/login"
            className="bg-white text-black px-6 py-3 rounded-lg font-medium hover:bg-slate-100 transition-colors"
          >
            Get started
          </Link>
          <a href="#features" className="text-sm text-slate-400 hover:text-white transition-colors">
            See how it works →
          </a>
        </div>

        {/* Faux dashboard preview */}
        <div className="mt-20 w-full max-w-4xl rounded-2xl border border-white/10 bg-white/[0.03] p-6 text-left">
          <div className="flex items-center gap-2 mb-4">
            <div className="w-3 h-3 rounded-full bg-red-500/50"></div>
            <div className="w-3 h-3 rounded-full bg-yellow-500/50"></div>
            <div className="w-3 h-3 rounded-full bg-green-500/50"></div>
          </div>
          <div className="grid grid-cols-3 gap-4">
            <div className="col-span-2 space-y-3">
              <div className="h-4 w-1/3 bg-white/10 rounded"></div>
              <div className="h-2 w-full bg-white/5 rounded"></div>
              <div className="h-2 w-5/6 bg-white/5 rounded"></div>
              <div className="h-2 w-4/6 bg-white/5 rounded"></div>
              <div className="mt-4 grid grid-cols-2 gap-3">
                {['Backend', 'Frontend', 'DevOps', 'Data / ML'].map(d => (
                  <div key={d} className="bg-white/5 rounded-lg p-3">
                    <div className="text-xs text-slate-500 mb-2">{d}</div>
                    <div className="h-1.5 bg-white/5 rounded-full overflow-hidden">
                      <div
                        className="h-full bg-gradient-to-r from-violet-500 to-indigo-500 rounded-full"
                        style={{ width: `${Math.floor(Math.random() * 50) + 40}%` }}
                      ></div>
                    </div>
                  </div>
                ))}
              </div>
            </div>
            <div className="space-y-3">
              <div className="bg-white/5 rounded-lg p-3">
                <div className="text-xs text-slate-500 mb-1">Health Score</div>
                <div className="text-3xl font-semibold text-white">74</div>
                <div className="text-xs text-emerald-400 mt-1">Good standing</div>
              </div>
              <div className="bg-white/5 rounded-lg p-3">
                <div className="text-xs text-slate-500 mb-2">Certs expiring</div>
                <div className="text-xs text-yellow-400">AWS CCP — 42 days</div>
              </div>
              <div className="bg-white/5 rounded-lg p-3">
                <div className="text-xs text-slate-500 mb-2">Stale skills</div>
                <div className="text-xs text-slate-400">PHP · jQuery · Perl</div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Features */}
      <section id="features" className="px-6 py-24 border-t border-white/5">
        <div className="max-w-4xl mx-auto">
          <h2 className="text-3xl font-semibold text-white text-center mb-4">Everything in one place</h2>
          <p className="text-slate-400 text-center mb-16">
            Built for engineers who want to stay ahead, not just stay employed.
          </p>
          <div className="grid sm:grid-cols-2 lg:grid-cols-3 gap-6">
            {features.map(f => (
              <div key={f.title} className="bg-white/[0.03] border border-white/10 rounded-xl p-6 hover:border-white/20 transition-colors">
                <div className="text-2xl mb-4 text-violet-400">{f.icon}</div>
                <h3 className="text-white font-medium mb-2">{f.title}</h3>
                <p className="text-sm text-slate-400 leading-relaxed">{f.description}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA */}
      <section className="px-6 py-24 border-t border-white/5 text-center">
        <h2 className="text-3xl font-semibold text-white mb-4">Ready to see yourself clearly?</h2>
        <p className="text-slate-400 mb-8">Your career data belongs to you. Not your employer.</p>
        <Link
          to="/login"
          className="inline-block bg-white text-black px-8 py-3 rounded-lg font-medium hover:bg-slate-100 transition-colors"
        >
          Get started for free
        </Link>
      </section>

      {/* Footer */}
      <footer className="border-t border-white/5 px-8 py-6 flex items-center justify-between text-xs text-slate-600">
        <span>Mirryu</span>
        <span>Your career, reflected back at you.</span>
      </footer>

    </div>
  )
}
