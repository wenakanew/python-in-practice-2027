import type { Metadata } from "next";
import { Download, FileText, Terminal, Wrench } from "lucide-react";
import { DOWNLOADS, SESSIONS } from "@/lib/event";

export const metadata: Metadata = {
  title: "Participant Resources & Downloads",
};

export default function ResourcesPage() {
  return (
    <div className="mx-auto max-w-6xl px-4 py-12 sm:px-6 lg:px-8">
      <p className="text-xs font-semibold uppercase tracking-widest text-teal-700">
        Preparation &amp; Open Access Materials
      </p>
      <h1 className="mt-1 text-3xl font-bold tracking-tight text-slate-900">
        Participant Resources
      </h1>
      <p className="mt-2 max-w-3xl text-sm leading-6 text-slate-600">
        Downloadable PDFs, presentation slides, installation steps, and runnable code
        folders for Python in Practice 2027. Everything works locally on standard student
        laptops with no paid cloud services or API keys required.
      </p>

      {/* Core PDF Downloads */}
      <section className="mt-10">
        <h2 className="flex items-center gap-2 text-xl font-bold text-slate-900">
          <FileText className="h-5 w-5 text-teal-600" /> Core PDF Documents
        </h2>
        <div className="mt-4 grid gap-4 md:grid-cols-2 lg:grid-cols-3">
          {DOWNLOADS.map((doc) => (
            <div
              key={doc.file}
              className="flex flex-col justify-between rounded-xl border border-slate-200 bg-white p-5 shadow-sm"
            >
              <div>
                <p className="font-mono-code text-[11px] font-semibold text-teal-700">
                  {doc.meta}
                </p>
                <h3 className="mt-2 text-base font-bold text-slate-900">{doc.title}</h3>
                <p className="mt-2 text-xs leading-5 text-slate-600">{doc.description}</p>
              </div>
              <a
                href={doc.file}
                className="mt-4 inline-flex w-fit items-center gap-1.5 rounded-md bg-[#0b1220] px-3.5 py-2 text-xs font-semibold text-white hover:bg-slate-800"
              >
                <Download className="h-3.5 w-3.5 text-teal-300" /> Download PDF
              </a>
            </div>
          ))}
        </div>
      </section>

      {/* Slide Decks */}
      <section className="mt-12">
        <h2 className="text-xl font-bold text-slate-900">
          Session Slide Decks (16:9 Widescreen PDFs)
        </h2>
        <div className="mt-4 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
          {SESSIONS.map((s) => (
            <div
              key={s.slug}
              className="flex flex-col justify-between rounded-xl border border-slate-800 bg-[#0b1220] p-5 text-white"
            >
              <div>
                <span className="font-mono-code text-xs font-bold text-teal-300">
                  SESSION {s.number}
                </span>
                <h3 className="mt-1.5 text-sm font-bold">{s.title}</h3>
                <p className="mt-1 text-xs text-slate-400">{s.subtitle}</p>
              </div>
              <a
                href={s.slidesPdf}
                className="mt-4 inline-flex w-fit items-center gap-1.5 rounded-md bg-teal-500 px-3 py-1.5 text-xs font-semibold text-slate-950 hover:bg-teal-400"
              >
                <Download className="h-3.5 w-3.5" /> Slides PDF
              </a>
            </div>
          ))}
        </div>
      </section>

      {/* Quick Setup */}
      <section className="mt-12 grid gap-6 lg:grid-cols-2">
        <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
          <h2 className="flex items-center gap-2 text-lg font-bold text-slate-900">
            <Terminal className="h-5 w-5 text-blue-600" /> Lightweight Setup Checklist
          </h2>
          <ol className="mt-4 list-decimal space-y-2 pl-5 text-sm text-slate-700">
            <li>Install <strong>Python 3.11 or newer</strong> (check “Add to PATH” on Windows).</li>
            <li>Install <strong>Git</strong> and <strong>Visual Studio Code</strong> (with the Python extension).</li>
            <li>Clone the public repository and create a virtual environment (<code className="rounded bg-slate-100 px-1 font-mono-code text-xs">.venv</code>).</li>
            <li>Install verified packages from <code className="rounded bg-slate-100 px-1 font-mono-code text-xs">curriculum/requirements.txt</code>.</li>
            <li>Run Session 1 tests and confirm <code className="rounded bg-slate-100 px-1 font-mono-code text-xs">pytest</code> passes before event day.</li>
          </ol>
          <pre className="mt-4 overflow-x-auto rounded-lg bg-[#0f172a] p-4 font-mono-code text-xs text-slate-100">
{`python -m venv .venv
# Windows: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r curriculum/requirements.txt
pytest -c curriculum/session-01/pytest.ini curriculum/session-01/tests`}
          </pre>
        </div>

        <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
          <h2 className="flex items-center gap-2 text-lg font-bold text-slate-900">
            <Wrench className="h-5 w-5 text-teal-600" /> Quick Troubleshooting Tips
          </h2>
          <ul className="mt-4 space-y-3 text-sm text-slate-700">
            <li>
              <strong>Windows PowerShell blocks activation:</strong> Run{" "}
              <code className="rounded bg-slate-100 px-1 font-mono-code text-xs">
                Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
              </code>{" "}
              or use Command Prompt (<code className="font-mono-code text-xs">activate.bat</code>).
            </li>
            <li>
              <strong>FastAPI port 8000 already in use:</strong> Pass{" "}
              <code className="rounded bg-slate-100 px-1 font-mono-code text-xs">--port 8001</code>{" "}
              to <code className="font-mono-code text-xs">uvicorn main:app --reload</code>.
            </li>
            <li>
              <strong>Missing <code className="font-mono-code text-xs">solutions</code> module in pytest:</strong> Run with{" "}
              <code className="rounded bg-slate-100 px-1 font-mono-code text-xs">
                pytest -c curriculum/session-01/pytest.ini curriculum/session-01/tests
              </code>.
            </li>
            <li>
              <strong>Full guides in repo:</strong> See <code className="font-mono-code text-xs">resources/installation/</code>{" "}
              (Windows, macOS, Linux, lightweight setup) and <code className="font-mono-code text-xs">resources/troubleshooting/common-issues.md</code>.
            </li>
          </ul>
        </div>
      </section>
    </div>
  );
}
