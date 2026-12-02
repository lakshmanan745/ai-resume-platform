"use client";

import { useState, useEffect } from "react";
import { useRouter } from "next/navigation";
import {
  UploadCloud,
  FileText,
  CheckCircle2,
  AlertTriangle,
  ArrowRight,
  Briefcase,
  Layers,
  Sparkles,
} from "lucide-react";
import { uploadResume, getJobRoles, JobRole } from "@/lib/api";

export default function UploadPage() {
  const router = useRouter();
  const [file, setFile] = useState<File | null>(null);
  const [projectTitle, setProjectTitle] = useState("");
  const [targetRoleId, setTargetRoleId] = useState("software-engineer");
  const [roles, setRoles] = useState<JobRole[]>([]);
  const [jobDescription, setJobDescription] = useState("");
  const [uploading, setUploading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [isDragOver, setIsDragOver] = useState(false);

  useEffect(() => {
    getJobRoles()
      .then((data) => setRoles(data))
      .catch((err) => console.error(err));
  }, []);

  const handleFileChange = (selectedFile: File) => {
    setError(null);
    const ext = selectedFile.name.toLowerCase().split(".").pop();
    if (ext !== "pdf" && ext !== "docx") {
      setError("Unsupported format. Please upload a PDF (.pdf) or Word (.docx) document.");
      return;
    }
    if (selectedFile.size > 15 * 1024 * 1024) {
      setError("File exceeds maximum allowed size of 15MB.");
      return;
    }
    setFile(selectedFile);
    if (!projectTitle) {
      setProjectTitle(selectedFile.name.replace(/\.[^/.]+$/, ""));
    }
  };

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault();
    setIsDragOver(false);
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      handleFileChange(e.dataTransfer.files[0]);
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!file) {
      setError("Please select a resume file first.");
      return;
    }

    try {
      setUploading(true);
      setError(null);
      const res = await uploadResume(file, projectTitle, targetRoleId);
      // Navigate to analysis page with project ID
      router.push(`/analyze/${res.project_id}`);
    } catch (err: any) {
      setError(err.message || "Failed to process resume document.");
      setUploading(false);
    }
  };

  return (
    <div className="py-12 max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
      <div className="text-center max-w-xl mx-auto mb-10">
        <h1 className="text-3xl font-black text-slate-900 tracking-tight">Upload & Parse Resume</h1>
        <p className="mt-2 text-xs sm:text-sm text-slate-500">
          Upload your existing resume. Our document engine analyzes geometry, typography, and sections without damaging your design.
        </p>
      </div>

      <form onSubmit={handleSubmit} className="space-y-6">
        {/* Drag and Drop Box */}
        <div
          onDragOver={(e) => {
            e.preventDefault();
            setIsDragOver(true);
          }}
          onDragLeave={() => setIsDragOver(false)}
          onDrop={handleDrop}
          className={`relative rounded-2xl border-2 border-dashed p-8 sm:p-12 text-center transition-all ${
            isDragOver
              ? "border-brand-500 bg-brand-50/50"
              : file
              ? "border-emerald-300 bg-emerald-50/20"
              : "border-slate-300 bg-white hover:border-slate-400"
          }`}
        >
          <input
            type="file"
            id="resume-file"
            accept=".pdf,.docx"
            onChange={(e) => e.target.files && handleFileChange(e.target.files[0])}
            className="sr-only"
          />

          <div className="flex flex-col items-center justify-center">
            <div
              className={`flex h-14 w-14 items-center justify-center rounded-2xl transition ${
                file ? "bg-emerald-100 text-emerald-700" : "bg-brand-50 text-brand-600"
              }`}
            >
              {file ? <FileText className="h-7 w-7" /> : <UploadCloud className="h-7 w-7" />}
            </div>

            {file ? (
              <div className="mt-4">
                <span className="text-sm font-bold text-slate-900 block">{file.name}</span>
                <span className="text-xs text-slate-500 mt-0.5 block">
                  {(file.size / (1024 * 1024)).toFixed(2)} MB • {file.name.endsWith(".pdf") ? "PDF Document" : "Word DOCX"}
                </span>
                <label
                  htmlFor="resume-file"
                  className="mt-3 inline-block text-xs font-semibold text-brand-600 hover:text-brand-700 cursor-pointer underline"
                >
                  Change Document
                </label>
              </div>
            ) : (
              <div className="mt-4">
                <label
                  htmlFor="resume-file"
                  className="cursor-pointer text-sm font-bold text-brand-600 hover:text-brand-700"
                >
                  Click to browse files
                </label>
                <span className="text-sm text-slate-500"> or drag and drop your resume here</span>
                <p className="mt-1.5 text-xs text-slate-400">Supported formats: PDF, DOCX (Max size: 15MB)</p>
              </div>
            )}
          </div>
        </div>

        {error && (
          <div className="rounded-xl border border-rose-200 bg-rose-50 p-4 text-xs text-rose-700 flex items-center gap-2">
            <AlertTriangle className="h-4 w-4 shrink-0" />
            <span>{error}</span>
          </div>
        )}

        {/* Project Options */}
        <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm space-y-4">
          <h3 className="text-sm font-bold text-slate-900 border-b border-slate-100 pb-3">Analysis Configuration</h3>

          <div>
            <label className="block text-xs font-semibold text-slate-700 mb-1.5">Project Title</label>
            <input
              type="text"
              value={projectTitle}
              onChange={(e) => setProjectTitle(e.target.value)}
              placeholder="e.g., Senior Full-Stack Engineer Resume"
              className="w-full rounded-xl border border-slate-200 px-3.5 py-2 text-xs focus:border-brand-500 focus:outline-none focus:ring-1 focus:ring-brand-500"
            />
          </div>

          <div>
            <label className="block text-xs font-semibold text-slate-700 mb-1.5">Target IT Job Role</label>
            <select
              value={targetRoleId}
              onChange={(e) => setTargetRoleId(e.target.value)}
              className="w-full rounded-xl border border-slate-200 px-3.5 py-2 text-xs bg-white focus:border-brand-500 focus:outline-none focus:ring-1 focus:ring-brand-500"
            >
              {roles.map((r) => (
                <option key={r.id} value={r.id}>
                  {r.title} ({r.category})
                </option>
              ))}
            </select>
          </div>

          <div>
            <div className="flex items-center justify-between mb-1.5">
              <label className="block text-xs font-semibold text-slate-700">
                Job Description (Optional)
              </label>
              <span className="text-[11px] text-slate-400">Paste JD to unlock custom ATS matching</span>
            </div>
            <textarea
              rows={4}
              value={jobDescription}
              onChange={(e) => setJobDescription(e.target.value)}
              placeholder="Paste the target job description requirements here..."
              className="w-full rounded-xl border border-slate-200 p-3 text-xs focus:border-brand-500 focus:outline-none focus:ring-1 focus:ring-brand-500"
            />
          </div>
        </div>

        <button
          type="submit"
          disabled={!file || uploading}
          className="w-full flex items-center justify-center gap-2 rounded-xl bg-brand-600 py-3.5 text-sm font-bold text-white shadow-md hover:bg-brand-700 disabled:opacity-50 transition"
        >
          {uploading ? (
            <span>Extracting Structure & Analyzing Content...</span>
          ) : (
            <>
              <Sparkles className="h-4 w-4" />
              <span>Parse & Analyze Resume</span>
              <ArrowRight className="h-4 w-4 ml-1" />
            </>
          )}
        </button>
      </form>
    </div>
  );
}
