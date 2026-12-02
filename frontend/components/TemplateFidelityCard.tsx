"use client";

import { CheckCircle2, ShieldCheck, AlertCircle, FileText } from "lucide-react";
import { FidelityReport } from "@/lib/api";

interface TemplateFidelityCardProps {
  report: FidelityReport;
}

export default function TemplateFidelityCard({ report }: TemplateFidelityCardProps) {
  return (
    <div className="rounded-2xl border border-indigo-100 bg-gradient-to-br from-indigo-50/40 via-white to-white p-6 shadow-sm">
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 border-b border-indigo-100/80 pb-5">
        <div>
          <div className="flex items-center gap-2">
            <ShieldCheck className="h-5 w-5 text-indigo-600" />
            <h3 className="text-base font-bold text-slate-900">Original Template Fidelity</h3>
          </div>
          <p className="mt-1 text-xs text-slate-500">
            Measures preservation of layout, section placement, font sizing, and visual geometry.
          </p>
        </div>

        <div className="flex items-center gap-2">
          <div className="rounded-xl bg-indigo-600 px-4 py-2 text-white shadow-sm flex items-center gap-2">
            <span className="text-2xl font-black">{report.fidelity_score}%</span>
            <span className="text-[11px] font-medium opacity-90 leading-tight">Fidelity<br/>Score</span>
          </div>
        </div>
      </div>

      <div className="mt-5 grid grid-cols-1 md:grid-cols-2 gap-3">
        {report.metrics.map((m) => (
          <div key={m.name} className="flex items-start gap-2.5 rounded-xl border border-slate-100 bg-white p-3">
            <CheckCircle2 className="h-4 w-4 text-emerald-500 shrink-0 mt-0.5" />
            <div>
              <div className="flex items-center justify-between gap-2">
                <span className="text-xs font-semibold text-slate-800">{m.name}</span>
                <span className="text-xs font-bold text-indigo-700">{m.score}%</span>
              </div>
              <p className="text-[11px] text-slate-500 mt-0.5">{m.details}</p>
            </div>
          </div>
        ))}
      </div>

      {report.fidelity_warnings && report.fidelity_warnings.length > 0 && (
        <div className="mt-4 rounded-xl border border-amber-200 bg-amber-50/70 p-3 text-xs text-amber-800">
          <div className="flex items-center gap-1.5 font-semibold">
            <AlertCircle className="h-4 w-4 text-amber-600" />
            <span>Fidelity Observation</span>
          </div>
          <ul className="mt-1.5 list-disc list-inside space-y-1 text-[11px]">
            {report.fidelity_warnings.map((w, i) => (
              <li key={i}>{w}</li>
            ))}
          </ul>
        </div>
      )}

      <div className="mt-4 flex items-center justify-between text-[11px] text-slate-400">
        <span>In-place editing mode: <strong>{report.in_place_editing_supported ? "Active" : "Reconstructed with geometry match"}</strong></span>
        <span>Page count: {report.original_page_count} page(s)</span>
      </div>
    </div>
  );
}
