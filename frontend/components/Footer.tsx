import Link from "next/link";
import { ShieldCheck, FileCheck2, Cpu, Lock } from "lucide-react";

export default function Footer() {
  return (
    <footer className="border-t border-slate-200 bg-slate-900 text-slate-300">
      <div className="mx-auto max-w-7xl px-4 py-12 sm:px-6 lg:px-8">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
          <div className="md:col-span-2">
            <span className="text-lg font-bold text-white tracking-tight">
              ResumeCraft<span className="text-brand-400">AI</span>
            </span>
            <p className="mt-2 text-sm text-slate-400 max-w-md leading-relaxed">
              Analyze intelligently. Improve honestly. Preserve the original design. Generate professionally.
              Built for software engineers, tech professionals, and career changers who want verifiable, high-impact resumes without generic cookie-cutter redesigns.
            </p>
            <div className="mt-4 flex flex-wrap gap-4 text-xs text-slate-400">
              <span className="flex items-center gap-1 text-emerald-400">
                <ShieldCheck className="h-4 w-4" /> Zero Data Fabrication
              </span>
              <span className="flex items-center gap-1 text-indigo-400">
                <FileCheck2 className="h-4 w-4" /> Exact Template In-Place Preservation
              </span>
              <span className="flex items-center gap-1 text-sky-400">
                <Lock className="h-4 w-4" /> Offline Fallback Ready
              </span>
            </div>
          </div>

          <div>
            <h4 className="text-xs font-semibold uppercase tracking-wider text-slate-200">Product</h4>
            <ul className="mt-3 space-y-2 text-sm text-slate-400">
              <li>
                <Link href="/upload" className="hover:text-white transition">Upload Resume</Link>
              </li>
              <li>
                <Link href="/dashboard" className="hover:text-white transition">Project Dashboard</Link>
              </li>
              <li>
                <Link href="/roles" className="hover:text-white transition">IT Roles Catalogue</Link>
              </li>
              <li>
                <Link href="/settings" className="hover:text-white transition">AI Provider Status</Link>
              </li>
            </ul>
          </div>

          <div>
            <h4 className="text-xs font-semibold uppercase tracking-wider text-slate-200">Tech Architecture</h4>
            <ul className="mt-3 space-y-2 text-sm text-slate-400">
              <li className="flex items-center gap-1.5"><Cpu className="h-3.5 w-3.5 text-slate-500" /> Next.js App Router & TypeScript</li>
              <li className="flex items-center gap-1.5"><Cpu className="h-3.5 w-3.5 text-slate-500" /> Python FastAPI & PyMuPDF</li>
              <li className="flex items-center gap-1.5"><Cpu className="h-3.5 w-3.5 text-slate-500" /> python-docx OOXML Editing</li>
              <li className="flex items-center gap-1.5"><Cpu className="h-3.5 w-3.5 text-slate-500" /> Explainable Weighted ATS Engine</li>
            </ul>
          </div>
        </div>

        <div className="mt-10 border-t border-slate-800 pt-6 flex flex-col sm:flex-row items-center justify-between text-xs text-slate-500">
          <p>© {new Date().getFullYear()} ResumeCraft AI. Open-source, production-ready implementation.</p>
          <p className="mt-2 sm:mt-0">All analyzed documents remain strictly user-controlled with full retention oversight.</p>
        </div>
      </div>
    </footer>
  );
}
