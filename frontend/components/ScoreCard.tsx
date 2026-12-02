"use client";

import { CheckCircle2, AlertTriangle, Info } from "lucide-react";

interface ScoreCardProps {
  overallScore: number;
  breakdown: {
    skills: number;
    experience: number;
    projects: number;
    keywords: number;
    education: number;
    readability: number;
  };
  providerUsed?: string;
}

export default function ScoreCard({ overallScore, breakdown, providerUsed }: ScoreCardProps) {
  // Score badge coloring
  const getScoreColor = (score: number) => {
    if (score >= 80) return "text-emerald-600 bg-emerald-50 border-emerald-200";
    if (score >= 65) return "text-amber-600 bg-amber-50 border-amber-200";
    return "text-rose-600 bg-rose-50 border-rose-200";
  };

  const getProgressColor = (score: number) => {
    if (score >= 80) return "bg-emerald-500";
    if (score >= 65) return "bg-amber-500";
    return "bg-rose-500";
  };

  const metrics = [
    { label: "Required Skills Match", score: breakdown.skills, weight: "40%", desc: "Direct match against role requirements" },
    { label: "Experience Relevance", score: breakdown.experience, weight: "20%", desc: "Semantic alignment of responsibilities" },
    { label: "Project Evidence", score: breakdown.projects, weight: "15%", desc: "Hands-on projects with target stack" },
    { label: "Keyword Coverage", score: breakdown.keywords, weight: "10%", desc: "Domain terminology and vocabulary" },
    { label: "Education & Certs", score: breakdown.education, weight: "10%", desc: "Degrees, credentials, and courses" },
    { label: "Readability & Structure", score: breakdown.readability, weight: "5%", desc: "Formatting, contact details, and headers" },
  ];

  return (
    <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 border-b border-slate-100 pb-6">
        <div>
          <div className="flex items-center gap-2">
            <h3 className="text-lg font-bold text-slate-900">Estimated ATS Match Score</h3>
            <span className="rounded-full bg-slate-100 px-2 py-0.5 text-[11px] font-medium text-slate-600">
              Explainable Model
            </span>
          </div>
          <p className="mt-1 text-xs text-slate-500">
            Weighted across 6 objective dimensions. Free from demographic, age, or career-gap bias.
          </p>
        </div>

        <div className="flex items-center gap-3">
          <div className={`flex flex-col items-center justify-center rounded-2xl border px-5 py-3 ${getScoreColor(overallScore)}`}>
            <span className="text-3xl font-extrabold tracking-tight">{overallScore}</span>
            <span className="text-[11px] font-semibold uppercase tracking-wider -mt-0.5">out of 100</span>
          </div>
        </div>
      </div>

      <div className="mt-6 grid grid-cols-1 md:grid-cols-2 gap-4">
        {metrics.map((m) => (
          <div key={m.label} className="rounded-xl border border-slate-100 bg-slate-50/60 p-3.5">
            <div className="flex items-center justify-between text-xs">
              <span className="font-semibold text-slate-700">{m.label}</span>
              <div className="flex items-center gap-2">
                <span className="text-slate-400 font-mono">Weight: {m.weight}</span>
                <span className="font-bold text-slate-900">{m.score}%</span>
              </div>
            </div>
            
            <div className="mt-2 h-2 w-full overflow-hidden rounded-full bg-slate-200">
              <div
                className={`h-full rounded-full transition-all duration-500 ${getProgressColor(m.score)}`}
                style={{ width: `${Math.min(100, Math.max(0, m.score))}%` }}
              />
            </div>
            <p className="mt-1.5 text-[11px] text-slate-500">{m.desc}</p>
          </div>
        ))}
      </div>

      <div className="mt-5 flex items-center justify-between rounded-xl bg-slate-50 px-4 py-2.5 text-xs text-slate-600 border border-slate-200/60">
        <div className="flex items-center gap-1.5">
          <Info className="h-4 w-4 text-brand-600" />
          <span>Engine: <strong className="text-slate-800">{providerUsed === "openai" ? "OpenAI GPT-4o-mini" : "Rule-Based NLP Engine"}</strong></span>
        </div>
        <span className="text-slate-400">Illustrative score; no commercial ATS bias</span>
      </div>
    </div>
  );
}
