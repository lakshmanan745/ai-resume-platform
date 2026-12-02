"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import {
  FileText,
  Download,
  Sparkles,
  CheckCircle2,
  AlertCircle,
  Plus,
  Trash2,
  RefreshCw,
  Eye,
  Sliders,
  ShieldCheck,
} from "lucide-react";
import {
  getProject,
  generateImprovedResume,
  compareResume,
  getDownloadUrl,
  getPreviewImageUrl,
  ParsedResumeData,
  FidelityReport,
  ComparisonDiff,
} from "@/lib/api";
import TemplateFidelityCard from "@/components/TemplateFidelityCard";
import DiffViewer from "@/components/DiffViewer";

export default function BuilderPage() {
  const params = useParams();
  const projectId = params?.id as string;

  const [projectData, setProjectData] = useState<any>(null);
  const [formData, setFormData] = useState<ParsedResumeData>({
    full_name: "",
    email: "",
    phone: "",
    location: "",
    summary: "",
    linkedin_url: "",
    github_url: "",
    portfolio_url: "",
    skills: [],
    experience: [],
    education: [],
    projects: [],
  });

  const [activeSection, setActiveSection] = useState<"summary" | "skills" | "experience" | "projects" | "education">("summary");
  const [newSkillName, setNewSkillName] = useState("");
  const [newSkillCategory, setNewSkillCategory] = useState("Programming Languages");

  const [generating, setGenerating] = useState(false);
  const [fidelityReport, setFidelityReport] = useState<FidelityReport | null>(null);
  const [diffs, setDiffs] = useState<ComparisonDiff[]>([]);
  const [pdfExportId, setPdfExportId] = useState<string | null>(null);
  const [docxExportId, setDocxExportId] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);
  const [previewTab, setPreviewTab] = useState<"diff" | "fidelity" | "original">("diff");

  useEffect(() => {
    if (projectId) {
      loadProject();
    }
  }, [projectId]);

  const loadProject = async () => {
    try {
      setLoading(true);
      const data = await getProject(projectId);
      setProjectData(data);
      if (data.parsed_data) {
        setFormData(data.parsed_data);
      }
      // Check if revision exists to load comparison
      if (data.latest_revision_id) {
        try {
          const comp = await compareResume(projectId, data.latest_revision_id);
          setDiffs(comp.diffs || []);
        } catch (e) {
          console.error(e);
        }
      }
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleAddSkill = () => {
    if (!newSkillName.trim()) return;
    const exists = formData.skills.some(
      (s) => s.canonical_name.toLowerCase() === newSkillName.trim().toLowerCase()
    );
    if (exists) {
      alert("This skill is already in your skills list.");
      return;
    }
    setFormData({
      ...formData,
      skills: [
        ...formData.skills,
        {
          canonical_name: newSkillName.trim(),
          category: newSkillCategory,
          confidence: 1.0,
          is_verified: true,
        },
      ],
    });
    setNewSkillName("");
  };

  const handleRemoveSkill = (skillName: string) => {
    setFormData({
      ...formData,
      skills: formData.skills.filter((s) => s.canonical_name !== skillName),
    });
  };

  const handleGenerateRevision = async () => {
    try {
      setGenerating(true);
      const res = await generateImprovedResume(projectId, formData);
      setFidelityReport(res.fidelity_report);
      setPdfExportId(res.pdf_export_id);
      setDocxExportId(res.docx_export_id);

      // Fetch comparison diff
      const comp = await compareResume(projectId, res.revision_id);
      setDiffs(comp.diffs || []);
      setPreviewTab("diff");
    } catch (err: any) {
      alert("Error generating revision: " + err.message);
    } finally {
      setGenerating(false);
    }
  };

  if (loading) {
    return <div className="py-24 text-center text-xs text-slate-400">Loading editor workspace...</div>;
  }

  return (
    <div className="py-8 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-6">
      {/* Header bar */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 border-b border-slate-200 pb-5">
        <div>
          <h1 className="text-2xl font-black text-slate-900 tracking-tight">
            Intelligent Resume Builder & Template Preserver
          </h1>
          <p className="mt-1 text-xs text-slate-500">
            Edit content with grounded verified facts. Original template design, fonts, and section geometry are preserved in-place.
          </p>
        </div>

        <div className="flex items-center gap-2.5">
          <button
            onClick={handleGenerateRevision}
            disabled={generating}
            className="flex items-center gap-2 rounded-xl bg-brand-600 px-5 py-2.5 text-xs font-bold text-white shadow-sm hover:bg-brand-700 disabled:opacity-50 transition"
          >
            {generating ? (
              <span>Preserving Layout & Exporting...</span>
            ) : (
              <>
                <Sparkles className="h-4 w-4" />
                <span>Save & Export Revision</span>
              </>
            )}
          </button>

          {pdfExportId && (
            <a
              href={getDownloadUrl(pdfExportId)}
              target="_blank"
              rel="noopener noreferrer"
              className="flex items-center gap-1.5 rounded-xl bg-slate-900 px-4 py-2.5 text-xs font-semibold text-white hover:bg-slate-800 transition"
            >
              <Download className="h-3.5 w-3.5" />
              <span>Download PDF</span>
            </a>
          )}

          {docxExportId && (
            <a
              href={getDownloadUrl(docxExportId)}
              target="_blank"
              rel="noopener noreferrer"
              className="flex items-center gap-1.5 rounded-xl border border-slate-300 bg-white px-4 py-2.5 text-xs font-semibold text-slate-700 hover:bg-slate-50 transition"
            >
              <Download className="h-3.5 w-3.5 text-slate-500" />
              <span>Download DOCX</span>
            </a>
          )}
        </div>
      </div>

      {/* Editor Grid: Left Form Controls, Right Side Comparison/Preview */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
        {/* Left Column: Section Editor */}
        <div className="lg:col-span-6 space-y-5">
          {/* Section Navigation Tabs */}
          <div className="flex flex-wrap gap-1 rounded-xl bg-slate-100 p-1 border border-slate-200 text-xs font-semibold">
            {[
              { id: "summary", label: "Summary" },
              { id: "skills", label: "Skills" },
              { id: "experience", label: "Experience" },
              { id: "projects", label: "Projects" },
              { id: "education", label: "Education" },
            ].map((tab) => (
              <button
                key={tab.id}
                onClick={() => setActiveSection(tab.id as any)}
                className={`rounded-lg px-3 py-1.5 transition ${
                  activeSection === tab.id ? "bg-white text-slate-900 shadow-sm" : "text-slate-600 hover:text-slate-900"
                }`}
              >
                {tab.label}
              </button>
            ))}
          </div>

          <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm space-y-4">
            {/* Section: Professional Summary */}
            {activeSection === "summary" && (
              <div className="space-y-4">
                <div>
                  <h3 className="text-sm font-bold text-slate-900">Professional Summary</h3>
                  <p className="text-xs text-slate-500 mt-0.5">
                    Refine your summary. Grounded in your confirmed skills; no fabricated qualifications.
                  </p>
                </div>

                <textarea
                  rows={6}
                  value={formData.summary || ""}
                  onChange={(e) => setFormData({ ...formData, summary: e.target.value })}
                  placeholder="Enter your professional summary..."
                  className="w-full rounded-xl border border-slate-200 p-3.5 text-xs leading-relaxed focus:border-brand-500 focus:outline-none focus:ring-1 focus:ring-brand-500"
                />
              </div>
            )}

            {/* Section: Technical Skills */}
            {activeSection === "skills" && (
              <div className="space-y-4">
                <div>
                  <h3 className="text-sm font-bold text-slate-900">Technical Skills</h3>
                  <p className="text-xs text-slate-500 mt-0.5">
                    Add verified skills to your existing Skills section without duplicating entries.
                  </p>
                </div>

                <div className="flex gap-2">
                  <input
                    type="text"
                    value={newSkillName}
                    onChange={(e) => setNewSkillName(e.target.value)}
                    placeholder="e.g., Kubernetes, PyTorch, GraphQL"
                    className="flex-1 rounded-xl border border-slate-200 px-3.5 py-2 text-xs focus:border-brand-500 focus:outline-none focus:ring-1 focus:ring-brand-500"
                  />
                  <select
                    value={newSkillCategory}
                    onChange={(e) => setNewSkillCategory(e.target.value)}
                    className="rounded-xl border border-slate-200 px-3 py-2 text-xs bg-white focus:outline-none"
                  >
                    <option value="Programming Languages">Languages</option>
                    <option value="Frontend Frameworks">Frontend</option>
                    <option value="Backend Frameworks">Backend</option>
                    <option value="Databases">Databases</option>
                    <option value="Cloud Platforms">Cloud</option>
                    <option value="DevOps">DevOps</option>
                    <option value="AI and Machine Learning">AI/ML</option>
                  </select>
                  <button
                    type="button"
                    onClick={handleAddSkill}
                    className="flex items-center gap-1 rounded-xl bg-brand-600 px-3.5 py-2 text-xs font-bold text-white hover:bg-brand-700 transition"
                  >
                    <Plus className="h-3.5 w-3.5" />
                    <span>Add</span>
                  </button>
                </div>

                <div className="flex flex-wrap gap-2 pt-2">
                  {formData.skills.map((s) => (
                    <div
                      key={s.canonical_name}
                      className="inline-flex items-center gap-1.5 rounded-lg bg-slate-50 border border-slate-200 px-2.5 py-1 text-xs text-slate-800"
                    >
                      <span>{s.canonical_name}</span>
                      <button
                        type="button"
                        onClick={() => handleRemoveSkill(s.canonical_name)}
                        className="text-slate-400 hover:text-rose-600"
                      >
                        <Trash2 className="h-3 w-3" />
                      </button>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Section: Experience */}
            {activeSection === "experience" && (
              <div className="space-y-4">
                <div>
                  <h3 className="text-sm font-bold text-slate-900">Work Experience</h3>
                  <p className="text-xs text-slate-500 mt-0.5">
                    Roles and achievements detected from your resume.
                  </p>
                </div>

                {formData.experience.map((exp, idx) => (
                  <div key={idx} className="rounded-xl border border-slate-200 p-4 space-y-2 text-xs">
                    <div className="flex items-center justify-between font-bold text-slate-900">
                      <span>{exp.company}</span>
                      <span className="text-slate-500 font-normal">{exp.start_date || "Present"}</span>
                    </div>
                    <div className="text-slate-700 font-medium">{exp.role}</div>
                    <div className="space-y-1.5 pt-2">
                      {exp.bullet_points.map((bp, bIdx) => (
                        <div key={bIdx} className="text-slate-600 pl-3 border-l-2 border-brand-200">
                          {bp}
                        </div>
                      ))}
                    </div>
                  </div>
                ))}
              </div>
            )}

            {/* Section: Projects */}
            {activeSection === "projects" && (
              <div className="space-y-4">
                <div>
                  <h3 className="text-sm font-bold text-slate-900">Projects</h3>
                  <p className="text-xs text-slate-500 mt-0.5">Key projects demonstrating verified technologies.</p>
                </div>

                {formData.projects.length === 0 ? (
                  <p className="text-xs text-slate-400">No project items parsed. Add one below.</p>
                ) : (
                  formData.projects.map((proj, idx) => (
                    <div key={idx} className="rounded-xl border border-slate-200 p-4 space-y-2 text-xs">
                      <div className="font-bold text-slate-900">{proj.title}</div>
                      {proj.technologies && (
                        <div className="text-[11px] text-brand-600 font-mono">
                          Tech: {proj.technologies.join(", ")}
                        </div>
                      )}
                      {proj.description && <p className="text-slate-600">{proj.description}</p>}
                    </div>
                  ))
                )}
              </div>
            )}

            {/* Section: Education */}
            {activeSection === "education" && (
              <div className="space-y-4">
                <div>
                  <h3 className="text-sm font-bold text-slate-900">Education</h3>
                  <p className="text-xs text-slate-500 mt-0.5">Degrees and academic institutions.</p>
                </div>

                {formData.education.map((edu, idx) => (
                  <div key={idx} className="rounded-xl border border-slate-200 p-4 space-y-1 text-xs">
                    <div className="font-bold text-slate-900">{edu.degree}</div>
                    <div className="text-slate-600">{edu.institution} {edu.graduation_year && `(${edu.graduation_year})`}</div>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>

        {/* Right Column: Visual Validation & Comparison */}
        <div className="lg:col-span-6 space-y-4">
          <div className="flex items-center justify-between border-b border-slate-200 pb-3">
            <h3 className="text-sm font-bold text-slate-900">Visual Validation & Review</h3>

            <div className="flex items-center gap-1 rounded-xl bg-slate-100 p-1 text-xs font-semibold">
              <button
                onClick={() => setPreviewTab("diff")}
                className={`rounded-lg px-2.5 py-1 transition ${
                  previewTab === "diff" ? "bg-white text-slate-900 shadow-sm" : "text-slate-600"
                }`}
              >
                Before / After Diff
              </button>
              <button
                onClick={() => setPreviewTab("fidelity")}
                className={`rounded-lg px-2.5 py-1 transition ${
                  previewTab === "fidelity" ? "bg-white text-slate-900 shadow-sm" : "text-slate-600"
                }`}
              >
                Fidelity Report
              </button>
              {projectData?.document?.file_type === "pdf" && (
                <button
                  onClick={() => setPreviewTab("original")}
                  className={`rounded-lg px-2.5 py-1 transition ${
                    previewTab === "original" ? "bg-white text-slate-900 shadow-sm" : "text-slate-600"
                  }`}
                >
                  Original Page View
                </button>
              )}
            </div>
          </div>

          {previewTab === "diff" && <DiffViewer diffs={diffs} />}

          {previewTab === "fidelity" && (
            fidelityReport ? (
              <TemplateFidelityCard report={fidelityReport} />
            ) : (
              <div className="rounded-2xl border border-dashed border-slate-200 p-10 text-center text-xs text-slate-500 bg-white">
                <ShieldCheck className="h-6 w-6 text-indigo-500 mx-auto mb-2" />
                Click <strong>"Save & Export Revision"</strong> to calculate and inspect the measurable template fidelity report.
              </div>
            )
          )}

          {previewTab === "original" && (
            <div className="rounded-2xl border border-slate-200 bg-white p-4 shadow-sm text-center">
              <span className="text-[11px] font-semibold text-slate-500 block mb-3">
                Original Uploaded PDF Rendering (PyMuPDF Vector Rasterization)
              </span>
              <img
                src={getPreviewImageUrl(projectId, 1)}
                alt="Original Resume Page 1"
                className="max-h-[600px] mx-auto border rounded-lg shadow-sm"
              />
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
