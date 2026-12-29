import type { Metadata } from "next";
import { MarkdownView } from "@/components/MarkdownView";
import { readDoc } from "@/lib/docs";

export const metadata: Metadata = {
  title: "Code of Conduct & Reporting",
};

export default function CodeOfConductPage() {
  const coc = readDoc("code-of-conduct.md");
  const reporting = readDoc("reporting-procedure.md");
  return (
    <div className="mx-auto max-w-4xl space-y-8 px-4 py-12 sm:px-6 lg:px-8">
      <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm sm:p-10">
        <MarkdownView content={coc} />
      </div>
      <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm sm:p-10">
        <MarkdownView content={reporting} />
      </div>
    </div>
  );
}
