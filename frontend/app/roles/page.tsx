"use client";

import { useEffect, useState } from "react";
import Link from "next/link";
import {
  Compass,
  Search,
  Filter,
  CheckCircle2,
  BookOpen,
  ArrowRight,
  Sparkles,
} from "lucide-react";
import { getJobRoles, getJobRoleCategories, JobRole } from "@/lib/api";
import SkillBadge from "@/components/SkillBadge";

export default function RolesPage() {
  const [roles, setRoles] = useState<JobRole[]>([]);
  const [categories, setCategories] = useState<string[]>([]);
  const [selectedCategory, setSelectedCategory] = useState<string>("");
  const [searchQuery, setSearchQuery] = useState<string>("");
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadData();
  }, []);

  const loadData = async () => {
    try {
      setLoading(true);
      const [rolesData, catData] = await Promise.all([
        getJobRoles(),
        getJobRoleCategories(),
      ]);
      setRoles(rolesData);
      setCategories(catData);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const filteredRoles = roles.filter((role) => {
    const matchesCategory = selectedCategory ? role.category === selectedCategory : true;
    const query = searchQuery.toLowerCase().trim();
    const matchesSearch =
      !query ||
      role.title.toLowerCase().includes(query) ||
      role.description.toLowerCase().includes(query) ||
      role.required_skills.some((s) => s.toLowerCase().includes(query));
    return matchesCategory && matchesSearch;
  });

  return (
    <div className="py-10 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 space-y-8">
      <div>
        <div className="inline-flex items-center gap-1.5 rounded-full bg-brand-50 border border-brand-200/60 px-3 py-1 text-xs font-semibold text-brand-700 mb-2">
          <Compass className="h-3.5 w-3.5 text-brand-600" />
          <span>Extensible IT Career Taxonomy</span>
        </div>
        <h1 className="text-3xl font-black text-slate-900 tracking-tight">IT Career Role Catalogue</h1>
        <p className="mt-1 text-xs sm:text-sm text-slate-500">
          Explore comprehensive job roles across 13 software and technology domains with mandatory requirements and suggested learning pathways.
        </p>
      </div>

      {/* Filter and Search Bar */}
      <div className="rounded-2xl border border-slate-200 bg-white p-4 shadow-sm flex flex-col sm:flex-row gap-3 items-center justify-between">
        <div className="relative w-full sm:w-96">
          <Search className="h-4 w-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2" />
          <input
            type="text"
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            placeholder="Search by job title, skill, or keyword..."
            className="w-full rounded-xl border border-slate-200 pl-9 pr-3.5 py-2 text-xs focus:border-brand-500 focus:outline-none focus:ring-1 focus:ring-brand-500"
          />
        </div>

        <div className="flex items-center gap-2 w-full sm:w-auto">
          <Filter className="h-4 w-4 text-slate-400" />
          <select
            value={selectedCategory}
            onChange={(e) => setSelectedCategory(e.target.value)}
            className="rounded-xl border border-slate-200 px-3 py-2 text-xs bg-white focus:outline-none w-full sm:w-64"
          >
            <option value="">All Categories ({roles.length} roles)</option>
            {categories.map((cat) => (
              <option key={cat} value={cat}>
                {cat}
              </option>
            ))}
          </select>
        </div>
      </div>

      {/* Roles Grid */}
      {loading ? (
        <div className="py-20 text-center text-xs text-slate-400">Loading career catalogue...</div>
      ) : filteredRoles.length === 0 ? (
        <div className="rounded-2xl border-2 border-dashed border-slate-200 p-12 text-center text-xs text-slate-500">
          No IT roles matched your search criteria.
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {filteredRoles.map((role) => (
            <div
              key={role.id}
              className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm hover:shadow-md transition flex flex-col justify-between"
            >
              <div>
                <span className="text-[10px] font-bold uppercase tracking-wider text-brand-600 bg-brand-50 border border-brand-200/50 rounded-md px-2 py-0.5">
                  {role.category}
                </span>

                <h3 className="mt-2 text-base font-bold text-slate-900">{role.title}</h3>
                <p className="mt-2 text-xs text-slate-600 line-clamp-2 leading-relaxed">
                  {role.description}
                </p>

                <div className="mt-4">
                  <span className="text-[11px] font-bold text-slate-700 block mb-1.5">Required Skills:</span>
                  <div className="flex flex-wrap gap-1.5">
                    {role.required_skills.slice(0, 5).map((s) => (
                      <span
                        key={s}
                        className="rounded-md bg-slate-100 px-2 py-0.5 text-[10px] font-medium text-slate-700"
                      >
                        {s}
                      </span>
                    ))}
                    {role.required_skills.length > 5 && (
                      <span className="text-[10px] text-slate-400 font-medium self-center">
                        +{role.required_skills.length - 5} more
                      </span>
                    )}
                  </div>
                </div>

                {role.suggested_learning && role.suggested_learning.length > 0 && (
                  <div className="mt-4 border-t border-slate-100 pt-3">
                    <span className="text-[11px] font-bold text-slate-700 block mb-1 flex items-center gap-1">
                      <BookOpen className="h-3 w-3 text-indigo-500" /> Suggested Upskilling:
                    </span>
                    <p className="text-[11px] text-slate-500 line-clamp-1">
                      {role.suggested_learning.join(" • ")}
                    </p>
                  </div>
                )}
              </div>

              <div className="mt-5 pt-3 border-t border-slate-100">
                <Link
                  href="/upload"
                  className="w-full flex items-center justify-center gap-1.5 rounded-xl bg-slate-50 border border-slate-200 py-2 text-xs font-semibold text-slate-700 hover:bg-brand-50 hover:text-brand-700 hover:border-brand-200 transition"
                >
                  <span>Target This Role</span>
                  <ArrowRight className="h-3 w-3" />
                </Link>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
