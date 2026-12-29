import Link from "next/link";
import {
  ArrowRight,
  BookOpen,
  Calendar,
  Clock,
  Code2,
  Cpu,
  Download,
  ExternalLink,
  MapPin,
  Server,
  Users,
} from "lucide-react";
import { LearningTrackDiagram } from "@/components/ArchitectureDiagram";
import { StatusBadge } from "@/components/StatusBadge";
import { EVENT, SESSIONS } from "@/lib/event";

const SESSION_ICONS = [Code2, Server, Cpu, Users];

export default function HomePage() {
  return (
    <>
      {/* Hero */}
      <section className="relative overflow-hidden bg-[#0b1220] text-white">
        <div className="bg-dev-grid absolute inset-0" aria-hidden="true" />
        <div className="relative mx-auto max-w-7xl px-4 py-16 sm:px-6 sm:py-24 lg:px-8">
          <div className="max-w-3xl">
            <div className="inline-flex items-center gap-2 rounded-full border border-teal-400/30 bg-teal-500/10 px-3 py-1 text-xs font-semibold uppercase tracking-wider text-teal-300">
              <span>{EVENT.organiser}</span>
              <span className="text-slate-500">&middot;</span>
              <span>One-Day Hands-On Workshop</span>
            </div>

            <h1 className="mt-6 text-4xl font-extrabold tracking-tight text-white sm:text-5xl lg:text-6xl">
              Python in Practice <span className="text-sky-400">2027</span>
            </h1>

            <p className="mt-5 text-lg leading-relaxed text-slate-300 sm:text-xl">
              {EVENT.tagline}
            </p>

            <div className="mt-6 flex flex-wrap gap-x-6 gap-y-2.5 text-sm text-slate-300">
              <span className="inline-flex items-center gap-2">
                <Calendar className="h-4 w-4 text-teal-400" />
                {EVENT.date}
              </span>
              <span className="inline-flex items-center gap-2">
                <Clock className="h-4 w-4 text-teal-400" />
                {EVENT.time}
              </span>
              <span className="inline-flex items-center gap-2">
                <MapPin className="h-4 w-4 text-teal-400" />
                {EVENT.venue}{" "}
                <span className="text-xs text-amber-300">(proposed)</span>
              </span>
            </div>

            <div className="mt-8 flex flex-wrap gap-3">
              <a
                href={EVENT.registrationUrl}
                target="_blank"
                rel="noopener noreferrer"
                className="inline-flex items-center gap-2 rounded-md bg-teal-500 px-5 py-3 text-sm font-semibold text-slate-950 transition-colors hover:bg-teal-400"
              >
                Register on GDG Community
                <ExternalLink className="h-4 w-4" />
              </a>
              <Link
                href="/curriculum/"
                className="inline-flex items-center gap-2 rounded-md border border-slate-700 bg-slate-900/70 px-5 py-3 text-sm font-semibold text-slate-100 transition-colors hover:border-sky-400 hover:text-white"
              >
                Explore 6-Hour Curriculum
                <ArrowRight className="h-4 w-4" />
              </Link>
              <Link
                href="/sponsorship/"
                className="inline-flex items-center gap-2 rounded-md border border-slate-700 px-5 py-3 text-sm font-semibold text-slate-300 transition-colors hover:bg-slate-800 hover:text-white"
              >
                Sponsorship Prospectus
              </Link>
            </div>
          </div>

          {/* Key Event Statistics */}
          <dl className="mt-14 grid grid-cols-2 gap-4 border-t border-slate-800 pt-8 sm:grid-cols-4">
            <div className="rounded-lg border border-slate-800 bg-slate-900/60 p-4">
              <dt className="text-xs font-semibold uppercase tracking-wider text-slate-400">
                Hands-On Python
              </dt>
              <dd className="mt-1 text-2xl font-bold text-white sm:text-3xl">
                {EVENT.technicalHours} hours
              </dd>
              <dd className="mt-0.5 text-xs text-slate-400">4 sessions &times; 90 min</dd>
            </div>
            <div className="rounded-lg border border-slate-800 bg-slate-900/60 p-4">
              <dt className="text-xs font-semibold uppercase tracking-wider text-slate-400">
                Expected Learners
              </dt>
              <dd className="mt-1 text-2xl font-bold text-white sm:text-3xl">
                ~{EVENT.expectedParticipants}
              </dd>
              <dd className="mt-0.5 text-xs text-slate-400">Students &amp; emerging devs</dd>
            </div>
            <div className="rounded-lg border border-slate-800 bg-slate-900/60 p-4">
              <dt className="text-xs font-semibold uppercase tracking-wider text-slate-400">
                Planned Mentors
              </dt>
              <dd className="mt-1 text-2xl font-bold text-white sm:text-3xl">
                {EVENT.plannedMentors}
              </dd>
              <dd className="mt-0.5 text-xs text-amber-300">Open positions (not confirmed)</dd>
            </div>
            <div className="rounded-lg border border-slate-800 bg-slate-900/60 p-4">
              <dt className="text-xs font-semibold uppercase tracking-wider text-slate-400">
                Target Ratio
              </dt>
              <dd className="mt-1 text-2xl font-bold text-white sm:text-3xl">
                {EVENT.mentorRatio}
              </dd>
              <dd className="mt-0.5 text-xs text-slate-400">Participants per mentor</dd>
            </div>
          </dl>
        </div>
      </section>

      {/* Brief intro + diagram */}
      <section className="mx-auto max-w-7xl px-4 py-16 sm:px-6 lg:px-8">
        <div className="grid items-center gap-10 lg:grid-cols-12">
          <div className="lg:col-span-5">
            <h2 className="text-2xl font-bold tracking-tight text-slate-900 sm:text-3xl">
              Built for real engineering, not passive slides
            </h2>
            <p className="mt-4 text-[15px] leading-7 text-slate-600">
              Many university learners meet Python only as textbook syntax.{" "}
              <strong>Python in Practice 2027</strong> bridges that gap in a single focused
              day — progressing from clean, tested Python modules to FastAPI backends,
              reliable AI integration with zero paid API keys, and a team-based Build Challenge.
            </p>
            <div className="mt-5 flex flex-wrap gap-2">
              <StatusBadge variant="handson">100% Open MIT Resources</StatusBadge>
              <StatusBadge variant="neutral">Python 3.11+</StatusBadge>
              <StatusBadge variant="neutral">No Paid API Required</StatusBadge>
            </div>
          </div>
          <div className="lg:col-span-7">
            <LearningTrackDiagram />
          </div>
        </div>
      </section>

      {/* Technical sessions overview */}
      <section className="border-y border-slate-200 bg-white py-16">
        <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
          <div className="flex flex-col justify-between gap-4 sm:flex-row sm:items-end">
            <div>
              <p className="text-xs font-semibold uppercase tracking-widest text-teal-700">
                Detailed Technical Curriculum
              </p>
              <h2 className="mt-1 text-3xl font-bold tracking-tight text-slate-900">
                Four Hands-On Sessions (6 Hours Total)
              </h2>
            </div>
            <Link
              href="/agenda/"
              className="inline-flex items-center gap-1.5 text-sm font-semibold text-blue-700 hover:text-blue-900"
            >
              View full day agenda <ArrowRight className="h-4 w-4" />
            </Link>
          </div>

          <div className="mt-10 grid gap-6 md:grid-cols-2">
            {SESSIONS.map((session, i) => {
              const Icon = SESSION_ICONS[i];
              return (
                <article
                  key={session.slug}
                  className="flex flex-col justify-between rounded-xl border border-slate-200 bg-[#f8fafc] p-6 transition-shadow hover:shadow-md"
                >
                  <div>
                    <div className="flex items-start justify-between gap-3">
                      <span className="inline-flex h-10 w-10 items-center justify-center rounded-lg bg-[#0b1220] text-teal-300">
                        <Icon className="h-5 w-5" />
                      </span>
                      <span className="font-mono-code text-xs font-semibold text-slate-500">
                        {session.time}
                      </span>
                    </div>
                    <h3 className="mt-4 text-xl font-bold text-slate-900">
                      Session {session.number}: {session.title}
                    </h3>
                    <p className="text-sm font-medium text-teal-700">{session.subtitle}</p>
                    <ul className="mt-4 flex flex-wrap gap-2">
                      {session.highlights.map((h) => (
                        <li
                          key={h}
                          className="rounded-md border border-slate-200 bg-white px-2.5 py-1 text-xs font-medium text-slate-700"
                        >
                          {h}
                        </li>
                      ))}
                    </ul>
                  </div>

                  <div className="mt-6 flex flex-wrap items-center gap-4 border-t border-slate-200 pt-4 text-sm">
                    <Link
                      href={`/curriculum/${session.slug}/`}
                      className="inline-flex items-center gap-1.5 font-semibold text-blue-700 hover:text-blue-900"
                    >
                      <BookOpen className="h-4 w-4" /> Lesson plan &amp; labs
                    </Link>
                    <a
                      href={session.slidesPdf}
                      className="inline-flex items-center gap-1.5 font-medium text-slate-600 hover:text-slate-900"
                    >
                      <Download className="h-4 w-4" /> Slides PDF
                    </a>
                  </div>
                </article>
              );
            })}
          </div>
        </div>
      </section>

      {/* Why attend & Outcomes */}
      <section className="mx-auto max-w-7xl px-4 py-16 sm:px-6 lg:px-8">
        <div className="grid gap-10 md:grid-cols-2">
          <div className="rounded-xl border border-slate-200 bg-white p-8">
            <h2 className="text-2xl font-bold text-slate-900">Why Attend</h2>
            <ul className="mt-4 space-y-3 text-sm leading-6 text-slate-700">
              <li>Learn practical software engineering workflows beyond basic Python syntax.</li>
              <li>Build and test a real FastAPI REST backend with interactive OpenAPI docs.</li>
              <li>Practice responsible AI integration using deterministic local adapters (no paid accounts).</li>
              <li>Ship a collaborative Python prototype with mentor feedback in Session 4.</li>
              <li>Keep all starter code, solutions, workbooks, and PDFs permanently for self-study.</li>
            </ul>
          </div>

          <div className="rounded-xl border border-slate-200 bg-white p-8">
            <h2 className="text-2xl font-bold text-slate-900">Expected Learning Outcomes</h2>
            <ul className="mt-4 space-y-3 text-sm leading-6 text-slate-700">
              <li>Refactor fragile scripts into modular, type-hinted, testable Python functions.</li>
              <li>Isolate project dependencies using <code className="rounded bg-slate-100 px-1 font-mono-code text-xs">venv</code> and pinned requirements files.</li>
              <li>Design validated JSON APIs and verify status codes (<code className="rounded bg-slate-100 px-1 font-mono-code text-xs">200/201/404/409/422</code>) with <code className="rounded bg-slate-100 px-1 font-mono-code text-xs">pytest</code>.</li>
              <li>Protect AI-powered applications with schema validation, safe fallbacks, and human review.</li>
              <li>Document projects clearly with setup instructions, tests, and known limitations.</li>
            </ul>
          </div>
        </div>
      </section>

      {/* Organiser & Sponsor CTA */}
      <section className="mx-auto max-w-7xl px-4 pb-20 sm:px-6 lg:px-8">
        <div className="grid gap-6 lg:grid-cols-12">
          <div className="rounded-xl border border-slate-200 bg-white p-7 lg:col-span-7">
            <p className="text-xs font-semibold uppercase tracking-widest text-slate-500">
              Organiser &amp; Transparency
            </p>
            <h2 className="mt-1 text-xl font-bold text-slate-900">{EVENT.organiser}</h2>
            <p className="mt-3 text-sm leading-6 text-slate-600">
              {EVENT.brandingDisclaimer}
            </p>
            <div className="mt-5 flex flex-wrap gap-3 text-sm">
              <Link href="/about/" className="font-semibold text-blue-700 hover:underline">
                About the event &rarr;
              </Link>
              <Link href="/resources/" className="font-semibold text-teal-700 hover:underline">
                Preparation &amp; downloads &rarr;
              </Link>
            </div>
          </div>

          <div className="flex flex-col justify-between rounded-xl bg-[#0b1220] p-7 text-white lg:col-span-5">
            <div>
              <p className="text-xs font-semibold uppercase tracking-widest text-teal-300">
                Support Open Python Education
              </p>
              <h2 className="mt-1 text-xl font-bold">Partner With Us</h2>
              <p className="mt-2.5 text-sm leading-6 text-slate-300">
                We are exploring USD 300 in prospective additional cash or in-kind support
                alongside a proposed PSF Grants Program request (USD 1,500) toward an
                estimated USD 1,800 workshop budget.
              </p>
            </div>
            <Link
              href="/sponsorship/"
              className="mt-5 inline-flex w-fit items-center gap-2 rounded-md bg-sky-400 px-4 py-2.5 text-sm font-semibold text-slate-950 transition-colors hover:bg-sky-300"
            >
              View Sponsorship Prospectus <ArrowRight className="h-4 w-4" />
            </Link>
          </div>
        </div>
      </section>
    </>
  );
}
