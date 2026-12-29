import type { Metadata } from "next";
import { MarkdownView } from "@/components/MarkdownView";
import { readDoc } from "@/lib/docs";

export const metadata: Metadata = {
  title: "About the Event",
};

export default function AboutPage() {
  const content = readDoc("about.md");
  return (
    <div className="mx-auto max-w-4xl px-4 py-12 sm:px-6 lg:px-8">
      <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm sm:p-10">
        <MarkdownView content={content} />
      </div>
    </div>
  );
}
