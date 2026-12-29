import type { Metadata } from "next";
import { Users } from "lucide-react";
import { StatusBadge } from "@/components/StatusBadge";

export const metadata: Metadata = {
  title: "Speakers & Mentors",
};

const OPEN_MENTORS = [
  { role: "Mentor 1", focus: "Session 1 — Python fundamentals, debugging & pytest" },
  { role: "Mentor 2", focus: "Sessions 1–2 — Clean code, virtual environments & Git" },
  { role: "Mentor 3", focus: "Session 2 — FastAPI, Pydantic validation & REST testing" },
  { role: "Mentor 4", focus: "Sessions 2–3 — API design, security & architecture" },
  { role: "Mentor 5", focus: "Session 3 — AI adapter pattern, validation & responsible AI" },
  { role: "Mentor 6", focus: "Session 4 — Build Challenge scoping, teamwork & demos" },
];

const INVITED_PROFILES = [
  "Python open-source and local community contributors",
  "Software and backend engineers",
  "AI and machine learning practitioners",
  "Google Developer Experts (GDEs)",
  "Microsoft Developer Advocates",
];

export default function SpeakersPage() {
  return (
    <div className="mx-auto max-w-5xl px-4 py-12 sm:px-6 lg:px-8">
      <p className="text-xs font-semibold uppercase tracking-widest text-teal-700">
        Contributors &amp; Facilitation
      </p>
      <h1 className="mt-1 text-3xl font-bold tracking-tight text-slate-900">
        Speakers &amp; Mentors
      </h1>
      <p className="mt-2 max-w-3xl text-sm leading-6 text-slate-600">
        We strictly distinguish confirmed contributors, prospective invitees, and open
        mentor positions. No fictional speaker profiles, biographies, photographs, or
        endorsements are listed here.
      </p>

      {/* Confirmed */}
      <section className="mt-8 rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="flex items-center justify-between gap-3">
          <h2 className="text-lg font-bold text-slate-900">Confirmed Contributors</h2>
          <StatusBadge variant="confirmed">Confirmed Only</StatusBadge>
        </div>
        <p className="mt-3 text-sm text-slate-600">
          No external speakers, panelists, or mentors are currently confirmed. Names and
          biographies will be published here only after written confirmation and consent.
        </p>
      </section>

      {/* Invited / Prospective */}
      <section className="mt-6 rounded-xl border border-amber-200 bg-amber-50/40 p-6">
        <div className="flex items-center justify-between gap-3">
          <h2 className="text-lg font-bold text-slate-900">
            Invited / Prospective Contributors
          </h2>
          <StatusBadge variant="prospective">Not Confirmed</StatusBadge>
        </div>
        <p className="mt-2 text-sm text-slate-700">
          For the <strong>Developer Spotlight: Building Beyond the Classroom</strong> panel
          (4:30 – 4:55 PM EAT) and optional technical demos, organisers intend to invite
          practitioners from the profiles below. Participation is{" "}
          <strong>not confirmed</strong> and does not imply institutional endorsement.
        </p>
        <ul className="mt-4 grid gap-2 sm:grid-cols-2">
          {INVITED_PROFILES.map((p) => (
            <li
              key={p}
              className="flex items-center justify-between rounded-lg border border-amber-200 bg-white px-3.5 py-2.5 text-sm text-slate-800"
            >
              <span>{p}</span>
              <span className="ml-2 text-[11px] font-semibold uppercase text-amber-700">
                Prospective
              </span>
            </li>
          ))}
        </ul>
      </section>

      {/* Open Mentor Positions */}
      <section className="mt-6 rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div>
            <h2 className="inline-flex items-center gap-2 text-lg font-bold text-slate-900">
              <Users className="h-5 w-5 text-sky-600" /> Open Volunteer Mentor Positions
            </h2>
            <p className="mt-1 text-sm text-slate-600">
              6 mentors planned to achieve a target <strong>10:1</strong> participant-to-mentor
              ratio (100+ expected attendees).
            </p>
          </div>
          <StatusBadge variant="open">6 Open Roles</StatusBadge>
        </div>

        <div className="mt-5 grid gap-3 sm:grid-cols-2">
          {OPEN_MENTORS.map((m) => (
            <div
              key={m.role}
              className="rounded-lg border border-slate-200 bg-slate-50 p-4"
            >
              <div className="flex items-center justify-between">
                <span className="font-mono-code text-xs font-bold text-slate-800">
                  {m.role}
                </span>
                <StatusBadge variant="open">Open</StatusBadge>
              </div>
              <p className="mt-2 text-sm text-slate-700">{m.focus}</p>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}
