"use client";

import { useState } from "react";
import {
  ShieldCheck,
  Cpu,
  Lock,
  Database,
  Trash2,
  CheckCircle2,
  Sliders,
  Info,
} from "lucide-react";

export default function SettingsPage() {
  const [retentionDays, setRetentionDays] = useState(30);
  const [offlineMode, setOfflineMode] = useState(false);

  return (
    <div className="py-10 max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 space-y-8">
      <div>
        <h1 className="text-3xl font-black text-slate-900 tracking-tight">Settings & Privacy</h1>
        <p className="mt-1 text-xs sm:text-sm text-slate-500">
          Configure AI provider options, retention controls, and inspect the ATS scoring weighting system.
        </p>
      </div>

      {/* 1. AI Provider Status */}
      <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm space-y-4">
        <div className="flex items-center gap-2 border-b border-slate-100 pb-3">
          <Cpu className="h-5 w-5 text-brand-600" />
          <h2 className="text-base font-bold text-slate-900">AI Provider Configuration</h2>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 text-xs">
          <div className="rounded-xl border border-slate-100 bg-slate-50 p-4">
            <span className="text-slate-500 font-medium block">Active Engine Status:</span>
            <span className="text-sm font-bold text-slate-900 mt-1 block flex items-center gap-1.5">
              <CheckCircle2 className="h-4 w-4 text-emerald-600" />
              Hybrid (OpenAI GPT-4o-mini & Rule-Based NLP)
            </span>
            <p className="text-[11px] text-slate-500 mt-1">
              Configured via environment variables on backend. Zero credentials exposed in browser bundle.
            </p>
          </div>

          <div className="rounded-xl border border-slate-100 bg-slate-50 p-4">
            <span className="text-slate-500 font-medium block">Offline Local Fallback:</span>
            <span className="text-sm font-bold text-slate-900 mt-1 block flex items-center gap-1.5">
              <ShieldCheck className="h-4 w-4 text-indigo-600" />
              100% Operational
            </span>
            <p className="text-[11px] text-slate-500 mt-1">
              If an external AI key is absent, the system executes deterministic NLP parsing with zero failure.
            </p>
          </div>
        </div>
      </div>

      {/* 2. ATS Scoring Weights Verification */}
      <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm space-y-4">
        <div className="flex items-center gap-2 border-b border-slate-100 pb-3">
          <Sliders className="h-5 w-5 text-brand-600" />
          <h2 className="text-base font-bold text-slate-900">Transparent ATS Scoring Weights</h2>
        </div>

        <p className="text-xs text-slate-600">
          Scoring weights sum strictly to 100% and are validated on every evaluation:
        </p>

        <div className="space-y-2 text-xs">
          {[
            { label: "Required Technical Skills", weight: "40%", desc: "Direct taxonomy matches against job requirements" },
            { label: "Relevant Experience", weight: "20%", desc: "Semantic responsibility and achievement relevance" },
            { label: "Project Relevance", weight: "15%", desc: "Real-world project evidence using target stack" },
            { label: "Keyword Coverage", weight: "10%", desc: "Domain terminology and contextual vocabulary" },
            { label: "Education & Certifications", weight: "10%", desc: "Degrees and verified technical certifications" },
            { label: "Document Readability & Structure", weight: "5%", desc: "Formatting, contact info, and clear typography" },
          ].map((w) => (
            <div key={w.label} className="flex items-center justify-between rounded-lg bg-slate-50 p-2.5 border border-slate-100">
              <div>
                <strong className="text-slate-800">{w.label}</strong>
                <span className="text-slate-400 text-[11px] ml-2">({w.desc})</span>
              </div>
              <span className="font-mono font-bold text-brand-600">{w.weight}</span>
            </div>
          ))}
        </div>
      </div>

      {/* 3. Privacy & Data Retention */}
      <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm space-y-4">
        <div className="flex items-center gap-2 border-b border-slate-100 pb-3">
          <Lock className="h-5 w-5 text-emerald-600" />
          <h2 className="text-base font-bold text-slate-900">Privacy & Data Retention Controls</h2>
        </div>

        <div className="space-y-3 text-xs text-slate-600 leading-relaxed">
          <p>
            • <strong>Data Grounding Guarantee:</strong> The platform will never invent qualifications, degrees, companies, or revenue metrics.
          </p>
          <p>
            • <strong>Zero Training Retention:</strong> Uploaded resume files and extracted text are never used to train public language models.
          </p>
          <p>
            • <strong>Secure Deletion:</strong> Deleting a project removes the original document from temporary storage and purges all parsed database records.
          </p>
        </div>
      </div>
    </div>
  );
}
