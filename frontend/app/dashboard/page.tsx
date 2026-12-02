"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import {
  FileText,
  UploadCloud,
  Clock,
  ArrowRight,
  Trash2,
  Edit3,
  Award,
  Sparkles,
  AlertCircle,
} from "lucide-react";
import { listProjects, deleteProject, ProjectSummary } from "@/lib/api";

export default function DashboardPage() {
  const [projects, setProjects] = useState<ProjectSummary[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    loadProjects();
  }, []);

  const loadProjects = async () => {
    try {
      setLoading(true);
      const data = await listProjects();
      setProjects(data);
    } catch (err: any) {
      setError(err.message || "Failed to load projects from server.");
    } finally {
      setLoading(false);
    }
  };

  const handleDelete = async (id: string) => {
    if (!confirm("Are you sure you want to delete this resume project?")) return;
    try {
      await deleteProject(id);
      setProjects(projects.filter((p) => p.id !== id));
    } catch (err: any) {
      alert("Failed to delete project: " + err.message);
    }
  };

  return (
    <div className="py-10 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 border-b border-slate-200 pb-6">
        <div>
          <h1 className="text-2xl font-black text-slate-900 tracking-tight">Your Resume Projects</h1>
          <p className="mt-1 text-xs text-slate-500">
            Manage your analyzed resumes, review latest scores, and continue editing.
          </p>
        </div>

        <Link
          href="/upload"
          className="flex items-center gap-2 rounded-xl bg-brand-600 px-4 py-2.5 text-xs font-bold text-white shadow-sm hover:bg-brand-700 transition"
        >
          <UploadCloud className="h-4 w-4" />
          <span>Upload New Resume</span>
        </Link>
      </div>

      {loading ? (
        <div className="py-20 text-center text-xs text-slate-400">Loading your projects...</div>
      ) : error ? (
        <div className="mt-6 rounded-xl border border-rose-200 bg-rose-50 p-4 text-xs text-rose-700 flex items-center gap-2">
          <AlertCircle className="h-4 w-4 shrink-0" />
          <span>{error}</span>
        </div>
      ) : projects.length === 0 ? (
        <div className="mt-8 rounded-2xl border-2 border-dashed border-slate-200 bg-white p-12 text-center">
          <div className="mx-auto flex h-12 w-12 items-center justify-center rounded-xl bg-brand-50 text-brand-600 mb-3">
            <FileText className="h-6 w-6" />
          </div>
          <h3 className="text-sm font-bold text-slate-900">No Resume Projects Yet</h3>
          <p className="mt-1 text-xs text-slate-500 max-w-sm mx-auto">
            Upload your first resume in PDF or DOCX format to analyze ATS compatibility and start improving without losing your layout.
          </p>
          <div className="mt-5">
            <Link
              href="/upload"
              className="inline-flex items-center gap-2 rounded-xl bg-brand-600 px-4 py-2 text-xs font-semibold text-white shadow-sm hover:bg-brand-700 transition"
            >
              <UploadCloud className="h-4 w-4" />
              <span>Upload Resume</span>
            </Link>
          </div>
        </div>
      ) : (
        <div className="mt-6 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
          {projects.map((p) => (
            <div
              key={p.id}
              className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm hover:shadow-md transition flex flex-col justify-between"
            >
              <div>
                <div className="flex items-start justify-between gap-2">
                  <div className="flex items-center gap-2">
                    <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-slate-100 text-slate-600">
                      <FileText className="h-4 w-4" />
                    </div>
                    <div>
                      <h3 className="text-sm font-bold text-slate-900 line-clamp-1">{p.title}</h3>
                      <span className="text-[11px] text-slate-400">
                        {p.target_role_title || "General Analysis"}
                      </span>
                    </div>
                  </div>

                  <span
                    className={`rounded-full px-2 py-0.5 text-[10px] font-semibold uppercase tracking-wider ${
                      p.status === "generated"
                        ? "bg-emerald-50 text-emerald-700 border border-emerald-200"
                        : p.status === "analyzed"
                        ? "bg-indigo-50 text-indigo-700 border border-indigo-200"
                        : "bg-slate-100 text-slate-600"
                    }`}
                  >
                    {p.status}
                  </span>
                </div>

                <div className="mt-4 flex items-center justify-between rounded-xl bg-slate-50 p-3 text-xs border border-slate-100">
                  <span className="text-slate-500 font-medium">Latest ATS Score:</span>
                  <span className="font-extrabold text-slate-900">
                    {p.latest_score !== null && p.latest_score !== undefined
                      ? `${p.latest_score}%`
                      : "Not analyzed"}
                  </span>
                </div>
              </div>

              <div className="mt-5 border-t border-slate-100 pt-3 flex items-center justify-between">
                <button
                  onClick={() => handleDelete(p.id)}
                  className="p-1.5 text-slate-400 hover:text-rose-600 rounded-lg hover:bg-rose-50 transition"
                  title="Delete project"
                >
                  <Trash2 className="h-4 w-4" />
                </button>

                <div className="flex items-center gap-2">
                  <Link
                    href={`/analyze/${p.id}`}
                    className="flex items-center gap-1 text-xs font-semibold text-slate-600 hover:text-slate-900 px-2.5 py-1.5 rounded-lg hover:bg-slate-100 transition"
                  >
                    <span>Score</span>
                  </Link>

                  <Link
                    href={`/builder/${p.id}`}
                    className="flex items-center gap-1 text-xs font-semibold text-brand-600 hover:text-brand-700 bg-brand-50 hover:bg-brand-100 px-3 py-1.5 rounded-lg transition"
                  >
                    <span>Editor</span>
                    <ArrowRight className="h-3.5 w-3.5" />
                  </Link>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
