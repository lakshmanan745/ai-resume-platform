"use client";

import { Check, X } from "lucide-react";

interface SkillBadgeProps {
  name: string;
  category?: string;
  status: "matched" | "missing" | "neutral";
  snippet?: string;
}

export default function SkillBadge({ name, category, status, snippet }: SkillBadgeProps) {
  const isMatched = status === "matched";
  const isMissing = status === "missing";

  return (
    <div
      title={snippet ? `Evidence snippet: ${snippet}` : undefined}
      className={`group relative inline-flex items-center gap-1.5 rounded-lg px-2.5 py-1 text-xs font-medium border transition-all ${
        isMatched
          ? "bg-emerald-50 text-emerald-800 border-emerald-200 hover:border-emerald-300"
          : isMissing
          ? "bg-rose-50 text-rose-800 border-rose-200 hover:border-rose-300"
          : "bg-slate-50 text-slate-700 border-slate-200"
      }`}
    >
      {isMatched && <Check className="h-3 w-3 text-emerald-600" />}
      {isMissing && <X className="h-3 w-3 text-rose-500" />}
      <span>{name}</span>
      {category && (
        <span className="text-[10px] opacity-60 font-normal">
          ({category})
        </span>
      )}
    </div>
  );
}
