"use client";

import { useEffect, useState } from "react";
import { useParams, useRouter } from "next/navigation";
import Link from "next/link";
import {
  Sparkles,
  ArrowRight,
  CheckCircle2,
  XCircle,
  AlertTriangle,
  Lightbulb,
  FileText,
  ThumbsUp,
  ThumbsDown,
  RefreshCw,
  Edit,
} from "lucide-react";
import ScoreCard from "@/components/ScoreCard";
import SkillBadge from "@/components/SkillBadge";
import {
  getProject,
  analyzeResume,
  acceptSuggestion,
  rejectSuggestion,
  AnalysisReport,
} from "@/lib/api";

export default function AnalysisPage() {
  const params = useParams();
  const router = useRouter();
  const projectId = params?.id as string;

  const [projectData, setProjectData] = useState<any>(null);
  const [analysis, setAnalysis] = useState<AnalysisReport | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [actionStatus, setActionStatus] = useState<Record<string, string>>({});

  useEffect(() => {
    if (projectId) {
      loadProjectAndAnalyze();
    }
  }, [projectId]);

  const loadProjectAndAnalyze = async () => {
    try {
      setLoading(true);
      const proj = await getProject(projectId);
      setProjectData(proj);

      // Trigger / retrieve analysis
      const report = await analyzeResume(
        projectId,
        proj.project.target_role_id,
        proj.project.job_description_raw
      );
      setAnalysis(report);
    } catch (err: any) {
      setError(err.message || "Failed to analyze resume.");
    } finally {
      setLoading(false);
    }
  };

  const handleAccept = async (sugId: string) => {
    try {
      await acceptSuggestion(sugId);
      setActionStatus((prev) => ({ ...prev, [sugId]: "accepted" }));
    } catch (err) {
      console.error(err);
    }
  };

  const handleReject = async (sugId: string) => {
    try {
      await rejectSuggestion(sugId);
      setActionStatus((prev) => ({ ...prev, [sugId]: "rejected" }));
    } catch (err) {
      console.error(err);
    }
  };

  if (loading) {
    return (
      <div className="py-24 text-center max-w-md mx-auto px-4">
        <div className="animate-spin h-8 w-8 border-4 border-brand-600 border-t-transparent rounded-full mx-auto mb-4" />
        <h2 className="text-base font-bold text-slate-900">Evaluating Resume Compatibility...</h2>
        <p className="mt-1 text-xs text-slate-500">
          Running taxonomy matcher, semantic experience evaluator, and ATS quality checks.
        </p>
      </div>
    );
  }

  if (error || !analysis) {
    return (
      <div className="py-16 max-w-lg mx-auto px-4 text-center">
        <div className="rounded-xl border border-rose-200 bg-rose-50 p-6 text-xs text-rose-700">
          <AlertTriangle className="h-6 w-6 text-rose-600 mx-auto mb-2" />
          <h3 className="text-sm font-bold text-rose-900">Analysis Error</h3>
          <p className="mt-1">{error || "Could not generate analysis report."}</p>
          <button
            onClick={loadProjectAndAnalyze}
            className="mt-4 rounded-lg bg-rose-600 px-4 py-2 text-xs font-semibold text-white"
          >
            Retry Analysis
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="py-10 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-8">
      {/* Header bar */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 border-b border-slate-200 pb-5">
        <div>
          <div className="flex items-center gap-2">
            <span className="text-xs font-semibold uppercase tracking-wider text-brand-600">
              Analysis Results
            </span>
            <span className="text-slate-300">•</span>
            <span className="text-xs text-slate-500 font-medium">
              Target: <strong className="text-slate-900">{projectData?.project?.target_role_title}</strong>
            </span>
          </div>
          <h1 className="text-2xl font-black text-slate-900 tracking-tight mt-1">
            {projectData?.project?.title || "Resume Report"}
          </h1>
        </div>

        <Link
          href={`/builder/${projectId}`}
          className="flex items-center gap-2 rounded-xl bg-brand-600 px-5 py-2.5 text-xs font-bold text-white shadow-sm hover:bg-brand-700 transition"
        >
          <Edit className="h-4 w-4" />
          <span>Open Resume Editor & Builder</span>
          <ArrowRight className="h-4 w-4" />
        </Link>
      </div>

      {/* 1. Score Breakdown Card */}
      <ScoreCard
        overallScore={analysis.overall_score}
        breakdown={analysis.score_breakdown}
        providerUsed={analysis.provider_used}
      />

      {/* 2. Skills Matching Section */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
          <div className="flex items-center justify-between border-b border-slate-100 pb-3 mb-4">
            <div className="flex items-center gap-2">
              <CheckCircle2 className="h-4 w-4 text-emerald-600" />
              <h3 className="text-sm font-bold text-slate-900">
                Matched Skills ({analysis.matched_skills.length})
              </h3>
            </div>
            <span className="text-[11px] text-slate-400">Detected in your resume</span>
          </div>

          <div className="flex flex-wrap gap-2">
            {analysis.matched_skills.map((s) => (
              <SkillBadge
                key={s.skill}
                name={s.skill}
                category={s.category}
                status="matched"
                snippet={s.source_snippet}
              />
            ))}
          </div>
        </div>

        <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
          <div className="flex items-center justify-between border-b border-slate-100 pb-3 mb-4">
            <div className="flex items-center gap-2">
              <XCircle className="h-4 w-4 text-rose-500" />
              <h3 className="text-sm font-bold text-slate-900">
                Missing Requirements ({analysis.missing_skills.length})
              </h3>
            </div>
            <span className="text-[11px] text-slate-400">Required by target role</span>
          </div>

          {analysis.missing_skills.length === 0 ? (
            <p className="text-xs text-emerald-700">Excellent! All core requirements detected in your resume.</p>
          ) : (
            <div className="flex flex-wrap gap-2">
              {analysis.missing_skills.map((s) => (
                <SkillBadge
                  key={s.skill}
                  name={s.skill}
                  category={s.importance}
                  status="missing"
                />
              ))}
            </div>
          )}
        </div>
      </div>

      {/* 3. Actionable AI Recommendations */}
      <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="border-b border-slate-100 pb-4 mb-5">
          <div className="flex items-center gap-2">
            <Lightbulb className="h-5 w-5 text-amber-500" />
            <h3 className="text-base font-bold text-slate-900">Actionable Improvement Suggestions</h3>
          </div>
          <p className="mt-1 text-xs text-slate-500">
            Review, accept, or reject improvements. Grounded strictly in user facts; no fabricated credentials.
          </p>
        </div>

        <div className="space-y-4">
          {analysis.suggestions.map((sug) => {
            const currentStatus = actionStatus[sug.id] || sug.status;
            return (
              <div
                key={sug.id}
                className={`rounded-xl border p-5 transition ${
                  currentStatus === "accepted"
                    ? "border-emerald-200 bg-emerald-50/30"
                    : currentStatus === "rejected"
                    ? "border-slate-200 bg-slate-50/60 opacity-60"
                    : "border-slate-200 bg-white"
                }`}
              >
                <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-100 pb-2.5">
                  <div className="flex items-center gap-2">
                    <span className="text-xs font-bold text-slate-900">{sug.section}</span>
                    <span className="text-xs text-slate-300">•</span>
                    <span className="text-xs font-semibold text-slate-700">{sug.issue}</span>
                  </div>

                  <div className="flex items-center gap-2">
                    <span className="rounded-full bg-slate-100 px-2 py-0.5 text-[10px] font-semibold uppercase text-slate-600">
                      {sug.priority} priority
                    </span>
                    {currentStatus !== "pending" && (
                      <span
                        className={`rounded-full px-2 py-0.5 text-[10px] font-bold uppercase tracking-wider ${
                          currentStatus === "accepted"
                            ? "bg-emerald-100 text-emerald-800"
                            : "bg-slate-200 text-slate-700"
                        }`}
                      >
                        {currentStatus}
                      </span>
                    )}
                  </div>
                </div>

                <div className="mt-3 grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
                  {sug.original_text && (
                    <div className="rounded-lg bg-rose-50/40 border border-rose-100 p-3">
                      <span className="block font-semibold text-rose-900 mb-1">Current Resume Text:</span>
                      <p className="text-slate-600">{sug.original_text}</p>
                    </div>
                  )}

                  <div className={`rounded-lg p-3 border ${sug.original_text ? "bg-emerald-50/50 border-emerald-100" : "col-span-2 bg-emerald-50/50 border-emerald-100"}`}>
                    <span className="block font-semibold text-emerald-900 mb-1">Recommended Action / Rewrite:</span>
                    <p className="text-slate-800 font-medium">{sug.suggested_text}</p>
                  </div>
                </div>

                <div className="mt-3 flex flex-col sm:flex-row sm:items-center justify-between gap-3 text-xs pt-2 border-t border-slate-50">
                  <p className="text-[11px] text-slate-500">
                    <strong>Why it matters:</strong> {sug.why_it_matters}
                  </p>

                  <div className="flex items-center gap-2 shrink-0">
                    <button
                      onClick={() => handleAccept(sug.id)}
                      disabled={currentStatus === "accepted"}
                      className="flex items-center gap-1 rounded-lg bg-emerald-600 px-3 py-1.5 text-[11px] font-bold text-white hover:bg-emerald-700 disabled:opacity-50 transition"
                    >
                      <ThumbsUp className="h-3 w-3" />
                      <span>Accept</span>
                    </button>
                    <button
                      onClick={() => handleReject(sug.id)}
                      disabled={currentStatus === "rejected"}
                      className="flex items-center gap-1 rounded-lg bg-slate-100 px-3 py-1.5 text-[11px] font-medium text-slate-600 hover:bg-slate-200 disabled:opacity-50 transition"
                    >
                      <ThumbsDown className="h-3 w-3" />
                      <span>Reject</span>
                    </button>
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
}
