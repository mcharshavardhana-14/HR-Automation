export default function Home() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center p-24">
      <div className="text-center">
        <h1 className="text-6xl font-bold text-gray-900 mb-4">
          HR Automation Platform
        </h1>
        <p className="text-xl text-gray-600 mb-8">
          AI-Powered Recruitment & Candidate Management
        </p>
        <div className="flex gap-4 justify-center">
          <a
            href="/login"
            className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-lg font-semibold"
          >
            Sign In
          </a>
          <a
            href="/register"
            className="bg-gray-200 hover:bg-gray-300 text-gray-800 px-6 py-3 rounded-lg font-semibold"
          >
            Get Started
          </a>
        </div>
      </div>
    </main>
  );
}
