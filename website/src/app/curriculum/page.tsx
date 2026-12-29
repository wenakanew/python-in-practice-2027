import type { Metadata } from "next";
import Link from "next/link";
import { ArrowRight, Download, FileCode2 } from "lucide-react";
import { SESSIONS } from "@/lib/event";

export const metadata: Metadata = {
  title: "Technical Curriculum",
};

export default function CurriculumIndexPage() {
  return (
    <div className="mx-auto max-w-6xl px-4 py-12 sm:px-6 lg:px-8">
      <div className="flex flex-col justify-between gap-4 sm:flex-row sm:items-end">
        <div>
          <p className="text-xs font-semibold uppercase tracking-widest text-teal-700">
            6 Hours Hands-On Instruction
          </p>
          <h1 className="mt-1 text-3xl font-bold tracking-tight text-slate-900">
            Technical Curriculum
          </h1>
          <p className="mt-2 max-w-2xl text-sm leading-6 text-slate-600">
            Every technical session includes detailed lesson plans, live coding demos,
            runnable starter code, complete solutions, automated <code className="rounded bg-slate-100 px-1 font-mono-code text-xs">pytest</code> suites,
            and downloadable slides. All exercises run on Python 3.11+ with zero paid API keys.
          </p>
        </div>
        <a
          href="/downloads/python-in-practice-2027-detailed-curriculum.pdf"
          className="inline-flex w-fit items-center gap-2 rounded-md bg-[#0b1220] px-4 py-2.5 text-sm font-semibold text-white hover:bg-slate-800"
        >
          <Download className="h-4 w-4 text-teal-300" /> Full Curriculum PDF (22 pp)
        </a>
      </div>

      <div className="mt-10 grid gap-6 md:grid-cols-2">
        {SESSIONS.map((s) => (
          <div
            key={s.slug}
            className="flex flex-col justify-between rounded-xl border border-slate-200 bg-white p-6 shadow-sm"
          >
            <div>
              <div className="flex items-center justify-between text-xs font-semibold">
                <span className="rounded bg-teal-50 px-2 py-0.5 font-mono-code text-teal-800">
                  SESSION {s.number} · {s.duration}
                </span>
                <span className="font-mono-code text-slate-500">{s.time}</span>
              </div>
              <h2 className="mt-4 text-xl font-bold text-slate-900">{s.title}</h2>
              <p className="text-sm font-medium text-blue-700">{s.subtitle}</p>
              <div className="mt-4 flex flex-wrap gap-1.5">
                {s.highlights.map((h) => (
                  <span
                    key={h}
                    className="rounded border border-slate-200 bg-slate-50 px-2 py-0.5 text-xs text-slate-700"
                  >
                    {h}
                  </span>
                ))}
              </div>
              <p className="mt-4 inline-flex items-center gap-1.5 font-mono-code text-xs text-slate-500">
                <FileCode2 className="h-3.5 w-3.5" /> {s.codeFolder}
              </p>
            </div>

            <div className="mt-6 flex flex-wrap items-center gap-4 border-t border-slate-100 pt-4 text-sm">
              <Link
                href={`/curriculum/${s.slug}/`}
                className="inline-flex items-center gap-1.5 font-semibold text-blue-700 hover:text-blue-900"
              >
                Read full session <ArrowRight className="h-4 w-4" />
              </Link>
              <a
                href={s.slidesPdf}
                className="inline-flex items-center gap-1.5 font-medium text-slate-600 hover:text-slate-900"
              >
                <Download className="h-4 w-4" /> Slides PDF
              </a>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
