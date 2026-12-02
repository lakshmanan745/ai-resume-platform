"use client";

import { ComparisonDiff } from "@/lib/api";
import { ArrowRight, CheckCircle2, RefreshCw, FileText } from "lucide-react";

interface DiffViewerProps {
  diffs: ComparisonDiff[];
}

export default function DiffViewer({ diffs }: DiffViewerProps) {
  if (!diffs || diffs.length === 0) {
    return (
      <div className="rounded-xl border border-dashed border-slate-200 p-8 text-center text-xs text-slate-500">
        No differences detected yet. Make edits to generate a revision.
      </div>
    );
  }

  return (
    <div className="space-y-4">
      {diffs.map((diff, index) => {
        const isModified = diff.change_type === "modified";
        const isAdded = diff.change_type === "added";
        const isPreserved = diff.change_type === "preserved";

        return (
          <div key={index} className="rounded-xl border border-slate-200 bg-white p-4 shadow-sm">
            <div className="flex items-center justify-between border-b border-slate-100 pb-2.5">
              <div className="flex items-center gap-2">
                <FileText className="h-4 w-4 text-brand-600" />
                <h4 className="text-xs font-bold text-slate-900">{diff.section}</h4>
              </div>

              <span
                className={`rounded-full px-2 py-0.5 text-[10px] font-semibold uppercase tracking-wider ${
                  isModified
                    ? "bg-amber-100 text-amber-800"
                    : isAdded
                    ? "bg-emerald-100 text-emerald-800"
                    : "bg-slate-100 text-slate-600"
                }`}
              >
                {diff.change_type}
              </span>
            </div>

            <div className="mt-3 grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
              <div className="rounded-lg bg-rose-50/40 border border-rose-100 p-3">
                <span className="block font-semibold text-rose-900 mb-1">Original Text</span>
                <p className="text-slate-600 leading-relaxed font-mono text-[11px] whitespace-pre-wrap">
                  {diff.original || "[No original text in this section]"}
                </p>
              </div>

              <div className="rounded-lg bg-emerald-50/50 border border-emerald-100 p-3">
                <span className="block font-semibold text-emerald-900 mb-1">Updated Version</span>
                <p className="text-slate-800 leading-relaxed font-mono text-[11px] whitespace-pre-wrap">
                  {diff.updated || "[Unchanged]"}
                </p>
              </div>
            </div>

            {diff.notes && (
              <p className="mt-2 text-[11px] text-slate-500 italic">
                Note: {diff.notes}
              </p>
            )}
          </div>
        );
      })}
    </div>
  );
}
