import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { ArrowLeft, Download, FileCode2 } from "lucide-react";
import { MarkdownView } from "@/components/MarkdownView";
import { readDoc } from "@/lib/docs";
import { SESSIONS } from "@/lib/event";

export function generateStaticParams() {
  return SESSIONS.map((s) => ({ slug: s.slug }));
}

export async function generateMetadata({
  params,
}: {
  params: Promise<{ slug: string }>;
}): Promise<Metadata> {
  const { slug } = await params;
  const session = SESSIONS.find((s) => s.slug === slug);
  return { title: session ? `Session ${session.number}: ${session.title}` : "Curriculum" };
}

export default async function SessionDetailPage({
  params,
}: {
  params: Promise<{ slug: string }>;
}) {
  const { slug } = await params;
  const session = SESSIONS.find((s) => s.slug === slug);
  if (!session) notFound();

  const content = readDoc(session.docFile);

  return (
    <div className="mx-auto max-w-4xl px-4 py-12 sm:px-6 lg:px-8">
      <div className="mb-6 flex flex-wrap items-center justify-between gap-3">
        <Link
          href="/curriculum/"
          className="inline-flex items-center gap-1.5 text-sm font-semibold text-blue-700 hover:text-blue-900"
        >
          <ArrowLeft className="h-4 w-4" /> Back to Curriculum
        </Link>
        <div className="flex flex-wrap gap-2">
          <span className="inline-flex items-center gap-1.5 rounded-md border border-slate-200 bg-white px-3 py-1.5 font-mono-code text-xs text-slate-700">
            <FileCode2 className="h-3.5 w-3.5 text-teal-600" /> {session.codeFolder}
          </span>
          <a
            href={session.slidesPdf}
            className="inline-flex items-center gap-1.5 rounded-md bg-[#0b1220] px-3 py-1.5 text-xs font-semibold text-white hover:bg-slate-800"
          >
            <Download className="h-3.5 w-3.5 text-teal-300" /> Download Slides PDF
          </a>
        </div>
      </div>

      <article className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm sm:p-10">
        <MarkdownView content={content} />
      </article>
    </div>
  );
}
