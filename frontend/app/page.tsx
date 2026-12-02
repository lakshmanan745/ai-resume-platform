"use client";

import { useState } from "react";
import Link from "next/link";
import {
  Sparkles,
  ShieldCheck,
  FileText,
  UploadCloud,
  CheckCircle2,
  ArrowRight,
  Cpu,
  Layers,
  FileCheck,
  HelpCircle,
  Code2,
  Check,
  Zap,
} from "lucide-react";
import ScoreCard from "@/components/ScoreCard";
import TemplateFidelityCard from "@/components/TemplateFidelityCard";
import SkillBadge from "@/components/SkillBadge";
import { SAMPLE_ANALYSIS_DATA } from "@/lib/sample-data";

export default function LandingPage() {
  const [activeTab, setActiveTab] = useState<"score" | "skills" | "suggestions" | "fidelity">("score");

  const faqs = [
    {
      q: "Does this platform replace my resume with a generic template?",
      a: "No! Unlike common resume builders that wipe out your formatting, our core engine preserves your uploaded document's typography, margins, columns, colors, and section placement. For DOCX, edits are performed directly in-place into OOXML paragraphs; for PDF, targeted region text replacement or exact coordinate reconstruction is used.",
    },
    {
      q: "Does the AI invent skills, degrees, or job titles?",
      a: "Never. Our core principle is 'Analyze intelligently. Improve honestly.' We strictly ground all suggestions in verified user input. If a metric or skill is missing from your background, we recommend it as a learning goal or ask you to verify it rather than hallucinating achievements.",
    },
    {
      q: "Can I use the analyzer without an OpenAI API key?",
      a: "Yes. The system includes a fully functional, deterministic rule-based NLP engine that extracts skills, computes ATS-compatibility scores, and generates grounded bullet improvements without requiring any paid API key or third-party cloud connection.",
    },
    {
      q: "Which file formats are supported?",
      a: "We support text-based PDF (.pdf) and Microsoft Word (.docx). Both can be exported as downloadable PDF and editable DOCX formats with selectable, ATS-readable text.",
    },
  ];

  return (
    <div className="flex flex-col">
      {/* 1. Hero Section */}
      <section className="relative overflow-hidden bg-white border-b border-slate-200/80 py-20 lg:py-28">
        <div className="absolute inset-0 bg-[radial-gradient(#e0e7ff_1px,transparent_1px)] [background-size:20px_20px] opacity-40" />
        <div className="relative mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 text-center">
          <div className="inline-flex items-center gap-2 rounded-full bg-brand-50 border border-brand-200/70 px-3.5 py-1 text-xs font-semibold text-brand-700 shadow-sm mb-6">
            <Sparkles className="h-3.5 w-3.5 text-brand-600" />
            <span>Next-Generation Career Tech Engine</span>
          </div>

          <h1 className="text-4xl sm:text-5xl lg:text-6xl font-black tracking-tight text-slate-900 max-w-4xl mx-auto leading-[1.12]">
            Analyze Intelligently. <br />
            <span className="text-transparent bg-clip-text bg-gradient-to-r from-brand-600 to-indigo-800">
              Preserve Your Design.
            </span>
          </h1>

          <p className="mt-6 text-lg sm:text-xl text-slate-600 max-w-2xl mx-auto leading-relaxed">
            The only AI resume analyzer and builder that identifies your actual document structure, calculates transparent ATS compatibility, and edits your resume{" "}
            <strong className="text-slate-900 font-semibold">without destroying your original layout.</strong>
          </p>

          <div className="mt-8 flex flex-col sm:flex-row items-center justify-center gap-4">
            <Link
              href="/upload"
              className="w-full sm:w-auto flex items-center justify-center gap-2.5 rounded-xl bg-brand-600 px-7 py-3.5 text-base font-bold text-white shadow-md shadow-brand-500/20 hover:bg-brand-700 transition"
            >
              <UploadCloud className="h-5 w-5" />
              <span>Upload Resume (PDF / DOCX)</span>
            </Link>
            <Link
              href="/roles"
              className="w-full sm:w-auto flex items-center justify-center gap-2 rounded-xl bg-slate-100 px-6 py-3.5 text-base font-semibold text-slate-700 hover:bg-slate-200/80 transition"
            >
              <Code2 className="h-5 w-5 text-slate-500" />
              <span>Browse 34+ IT Career Roles</span>
            </Link>
          </div>

          <div className="mt-12 flex flex-wrap items-center justify-center gap-8 text-xs font-medium text-slate-500">
            <span className="flex items-center gap-1.5 text-slate-700">
              <ShieldCheck className="h-4 w-4 text-emerald-600" /> Zero Hallucinations Guaranteed
            </span>
            <span className="flex items-center gap-1.5 text-slate-700">
              <FileCheck className="h-4 w-4 text-indigo-600" /> In-Place DOCX & Vector PDF Output
            </span>
            <span className="flex items-center gap-1.5 text-slate-700">
              <Zap className="h-4 w-4 text-amber-500" /> 178+ Canonical Skills Taxonomy
            </span>
          </div>
        </div>
      </section>

      {/* 2. How It Works */}
      <section className="py-20 bg-slate-50 border-b border-slate-200">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
          <div className="text-center max-w-2xl mx-auto">
            <h2 className="text-xs font-bold uppercase tracking-wider text-brand-600">Step-by-Step Pipeline</h2>
            <p className="mt-2 text-3xl font-extrabold tracking-tight text-slate-900">
              How ResumeCraft AI Works
            </p>
          </div>

          <div className="mt-14 grid grid-cols-1 md:grid-cols-4 gap-6">
            {[
              {
                step: "01",
                title: "Upload & Classify",
                desc: "Upload PDF or DOCX. We validate signatures, classify single/multi-column geometry, and extract text without rasterization.",
              },
              {
                step: "02",
                title: "Match & Score",
                desc: "Select an IT role or paste a job description. We calculate explainable ATS scores across skills, experience, and keywords.",
              },
              {
                step: "03",
                title: "Review & Refine",
                desc: "Accept or reject AI suggestions. Add newly verified certifications, projects, or skills into existing sections.",
              },
              {
                step: "04",
                title: "Preserve & Export",
                desc: "Download high-fidelity PDF and DOCX documents with your original font styling, margins, and sections completely intact.",
              },
            ].map((s) => (
              <div key={s.step} className="rounded-2xl border border-slate-200/80 bg-white p-6 shadow-sm relative">
                <span className="text-3xl font-black text-brand-100">{s.step}</span>
                <h3 className="mt-3 text-base font-bold text-slate-900">{s.title}</h3>
                <p className="mt-2 text-xs text-slate-600 leading-relaxed">{s.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* 3. Interactive Sample Analysis Preview */}
      <section className="py-20 bg-white border-b border-slate-200">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
          <div className="flex flex-col md:flex-row md:items-end justify-between gap-4">
            <div>
              <div className="inline-flex items-center gap-1.5 rounded-md bg-amber-50 border border-amber-200 px-2.5 py-0.5 text-[11px] font-semibold text-amber-800 mb-2">
                Clearly Labeled Interactive Sample Data
              </div>
              <h2 className="text-2xl sm:text-3xl font-extrabold tracking-tight text-slate-900">
                Live Resume Analysis Preview
              </h2>
              <p className="mt-1 text-sm text-slate-500">
                Candidate: <strong className="text-slate-800">{SAMPLE_ANALYSIS_DATA.candidate_name}</strong> | Target Role: <strong className="text-brand-600">{SAMPLE_ANALYSIS_DATA.target_role}</strong>
              </p>
            </div>

            {/* Preview Navigation Tabs */}
            <div className="flex items-center gap-1 rounded-xl bg-slate-100 p-1 border border-slate-200 text-xs font-semibold">
              <button
                onClick={() => setActiveTab("score")}
                className={`rounded-lg px-3 py-1.5 transition ${
                  activeTab === "score" ? "bg-white text-slate-900 shadow-sm" : "text-slate-600 hover:text-slate-900"
                }`}
              >
                ATS Breakdown
              </button>
              <button
                onClick={() => setActiveTab("skills")}
                className={`rounded-lg px-3 py-1.5 transition ${
                  activeTab === "skills" ? "bg-white text-slate-900 shadow-sm" : "text-slate-600 hover:text-slate-900"
                }`}
              >
                Skills Alignment
              </button>
              <button
                onClick={() => setActiveTab("suggestions")}
                className={`rounded-lg px-3 py-1.5 transition ${
                  activeTab === "suggestions" ? "bg-white text-slate-900 shadow-sm" : "text-slate-600 hover:text-slate-900"
                }`}
              >
                Recommendations
              </button>
              <button
                onClick={() => setActiveTab("fidelity")}
                className={`rounded-lg px-3 py-1.5 transition ${
                  activeTab === "fidelity" ? "bg-white text-slate-900 shadow-sm" : "text-slate-600 hover:text-slate-900"
                }`}
              >
                Design Fidelity
              </button>
            </div>
          </div>

          <div className="mt-8">
            {activeTab === "score" && (
              <ScoreCard
                overallScore={SAMPLE_ANALYSIS_DATA.overall_score}
                breakdown={SAMPLE_ANALYSIS_DATA.score_breakdown}
                providerUsed={SAMPLE_ANALYSIS_DATA.provider_used}
              />
            )}

            {activeTab === "skills" && (
              <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
                <h3 className="text-sm font-bold text-slate-900 mb-3">Matched Technical Skills</h3>
                <div className="flex flex-wrap gap-2">
                  {SAMPLE_ANALYSIS_DATA.matched_skills.map((s) => (
                    <SkillBadge
                      key={s.skill}
                      name={s.skill}
                      category={s.category}
                      status="matched"
                      snippet={s.snippet}
                    />
                  ))}
                </div>

                <h3 className="text-sm font-bold text-slate-900 mt-6 mb-3">Missing Role Requirements</h3>
                <div className="flex flex-wrap gap-2">
                  {SAMPLE_ANALYSIS_DATA.missing_skills.map((s) => (
                    <SkillBadge
                      key={s.skill}
                      name={s.skill}
                      category={s.importance}
                      status="missing"
                    />
                  ))}
                </div>
              </div>
            )}

            {activeTab === "suggestions" && (
              <div className="space-y-4">
                {SAMPLE_ANALYSIS_DATA.suggestions.map((sug) => (
                  <div key={sug.id} className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
                    <div className="flex items-center justify-between border-b border-slate-100 pb-2.5">
                      <div className="flex items-center gap-2">
                        <span className="text-xs font-bold text-slate-900">{sug.section}</span>
                        <span className="text-xs text-slate-400">•</span>
                        <span className="text-xs text-slate-600">{sug.issue}</span>
                      </div>
                      <span className="rounded-full bg-amber-50 border border-amber-200 px-2 py-0.5 text-[10px] font-semibold uppercase text-amber-800">
                        {sug.priority} priority
                      </span>
                    </div>

                    <div className="mt-3 grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
                      <div className="rounded-lg bg-rose-50/50 border border-rose-100 p-3">
                        <span className="block font-semibold text-rose-900 mb-1">Before:</span>
                        <p className="text-slate-600">{sug.original_text}</p>
                      </div>
                      <div className="rounded-lg bg-emerald-50/60 border border-emerald-100 p-3">
                        <span className="block font-semibold text-emerald-900 mb-1">Suggested Rewrite:</span>
                        <p className="text-slate-800 font-medium">{sug.suggested_text}</p>
                      </div>
                    </div>
                    <p className="mt-2 text-[11px] text-slate-500">Why: {sug.why_it_matters}</p>
                  </div>
                ))}
              </div>
            )}

            {activeTab === "fidelity" && (
              <TemplateFidelityCard report={SAMPLE_ANALYSIS_DATA.fidelity_report as any} />
            )}
          </div>
        </div>
      </section>

      {/* 4. Template Preservation Highlight */}
      <section className="py-20 bg-slate-900 text-white">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
            <div>
              <span className="text-xs font-bold uppercase tracking-wider text-brand-400">
                Highest-Priority Architectural Principle
              </span>
              <h2 className="mt-2 text-3xl sm:text-4xl font-extrabold tracking-tight text-white leading-tight">
                No Generic Templates. <br />
                Your Original Resume, Preserved.
              </h2>
              <p className="mt-4 text-sm text-slate-300 leading-relaxed">
                Most tools take your carefully crafted 2-column resume or custom typography and dump it into a cookie-cutter template.
                ResumeCraft AI operates differently:
              </p>

              <div className="mt-6 space-y-3.5 text-xs text-slate-300">
                <div className="flex items-start gap-2.5">
                  <CheckCircle2 className="h-4 w-4 text-emerald-400 shrink-0 mt-0.5" />
                  <span><strong>Targeted OOXML DOCX In-Place Edits:</strong> Retains fonts, styles, tables, headers, and margins without rebuilding XML from scratch.</span>
                </div>
                <div className="flex items-start gap-2.5">
                  <CheckCircle2 className="h-4 w-4 text-emerald-400 shrink-0 mt-0.5" />
                  <span><strong>PDF Bounding-Box Layout Replacement:</strong> Identifies exact block coordinates to cleanly redact and insert updated text.</span>
                </div>
                <div className="flex items-start gap-2.5">
                  <CheckCircle2 className="h-4 w-4 text-emerald-400 shrink-0 mt-0.5" />
                  <span><strong>Same Appropriate Locations:</strong> New skills go into Skills, new experience into Experience. Never appended randomly.</span>
                </div>
              </div>
            </div>

            <div className="rounded-2xl border border-slate-700 bg-slate-800/80 p-6 shadow-xl">
              <h3 className="text-sm font-bold text-white mb-4">Measurable Template Fidelity Guarantee</h3>
              <div className="space-y-3">
                {[
                  { name: "Geometry & Margin Preservation", val: "100%" },
                  { name: "Section Order Fidelity", val: "100%" },
                  { name: "Font Hierarchy & Heading Match", val: "95%+" },
                  { name: "Text Selectability & ATS Parseability", val: "100%" },
                ].map((item) => (
                  <div key={item.name} className="flex items-center justify-between rounded-lg bg-slate-900/60 p-3 text-xs border border-slate-700/60">
                    <span className="text-slate-300 font-medium">{item.name}</span>
                    <span className="font-bold text-emerald-400 font-mono">{item.val}</span>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* 5. FAQs */}
      <section className="py-20 bg-white">
        <div className="mx-auto max-w-5xl px-4 sm:px-6 lg:px-8">
          <div className="text-center">
            <h2 className="text-2xl sm:text-3xl font-extrabold text-slate-900">Frequently Asked Questions</h2>
            <p className="mt-2 text-sm text-slate-500">Transparent answers on our technology, scoring, and data handling.</p>
          </div>

          <div className="mt-12 space-y-4">
            {faqs.map((f, i) => (
              <div key={i} className="rounded-xl border border-slate-200 bg-slate-50/50 p-5">
                <h3 className="text-sm font-bold text-slate-900 flex items-center gap-2">
                  <HelpCircle className="h-4 w-4 text-brand-600" />
                  {f.q}
                </h3>
                <p className="mt-2 text-xs text-slate-600 leading-relaxed pl-6">{f.a}</p>
              </div>
            ))}
          </div>
        </div>
      </section>
    </div>
  );
}
