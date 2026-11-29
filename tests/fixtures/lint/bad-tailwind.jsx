import { Inter } from 'next/font/google'

const inter = Inter({ subsets: ['latin'] })

export default function Landing() {
  return (
    <main className={inter.className}>
      <section className="text-center py-24 bg-gradient-to-r from-indigo-500 via-purple-500 to-blue-500">
        <h1 className="text-5xl font-bold text-white">Build better products</h1>
        <p className="text-gray-600">The all-in-one platform.</p>
      </section>
      <section className="grid md:grid-cols-3 gap-6">
        {features.map((f) => (
          <div key={f.title} className="rounded-2xl shadow-lg p-6 bg-white">
            <h3>{f.title}</h3><p>{f.body}</p>
          </div>
        ))}
        <div className="rounded-2xl shadow-lg" /><div className="rounded-2xl shadow-lg" />
      </section>
    </main>
  )
}
