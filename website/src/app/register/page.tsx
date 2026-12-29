import type { Metadata } from "next";
import { Calendar, Clock, ExternalLink, Mail, MapPin, ShieldCheck } from "lucide-react";
import Link from "next/link";
import { EVENT } from "@/lib/event";

export const metadata: Metadata = {
  title: "Registration & Contact",
};

export default function RegisterPage() {
  return (
    <div className="mx-auto max-w-4xl px-4 py-12 sm:px-6 lg:px-8">
      <p className="text-xs font-semibold uppercase tracking-widest text-teal-700">
        Join Python in Practice 2027
      </p>
      <h1 className="mt-1 text-3xl font-bold tracking-tight text-slate-900">
        Registration &amp; Contact
      </h1>

      <section className="mt-8 rounded-xl bg-[#0b1220] p-8 text-white shadow-sm">
        <h2 className="text-2xl font-bold">Official Registration Page</h2>
        <p className="mt-2 max-w-2xl text-sm leading-6 text-slate-300">
          Reserve your spot on the official GDG on Campus Zetech event page. Expected
          workshop capacity is approximately {EVENT.expectedParticipants} participants.
        </p>

        <div className="mt-5 grid gap-3 text-sm text-slate-300 sm:grid-cols-3">
          <div className="inline-flex items-center gap-2">
            <Calendar className="h-4 w-4 text-teal-400" /> {EVENT.date}
          </div>
          <div className="inline-flex items-center gap-2">
            <Clock className="h-4 w-4 text-teal-400" /> {EVENT.time}
          </div>
          <div className="inline-flex items-center gap-2">
            <MapPin className="h-4 w-4 text-teal-400" /> Ruiru, Kenya (proposed)
          </div>
        </div>

        <a
          href={EVENT.registrationUrl}
          target="_blank"
          rel="noopener noreferrer"
          className="mt-6 inline-flex items-center gap-2 rounded-md bg-teal-500 px-5 py-3 text-sm font-semibold text-slate-950 transition-colors hover:bg-teal-400"
        >
          Register on gdg.community.dev <ExternalLink className="h-4 w-4" />
        </a>

        <p className="mt-3 break-all font-mono-code text-[11px] text-slate-400">
          {EVENT.registrationUrl}
        </p>
      </section>

      <section className="mt-8 grid gap-6 md:grid-cols-2">
        <div className="rounded-xl border border-slate-200 bg-white p-6">
          <h2 className="flex items-center gap-2 text-lg font-bold text-slate-900">
            <Mail className="h-5 w-5 text-blue-600" /> Partnership &amp; Organiser Contact
          </h2>
          <p className="mt-2 text-sm text-slate-600">
            Organiser: <strong>{EVENT.organiser}</strong>
          </p>
          <p className="mt-3 text-xs font-semibold uppercase tracking-wide text-slate-500">
            Email
          </p>
          <a
            href={`mailto:${EVENT.contactEmail}`}
            className="mt-1 inline-block rounded border border-blue-200 bg-blue-50 px-2.5 py-1.5 font-mono-code text-xs font-semibold text-blue-900 hover:bg-blue-100"
          >
            {EVENT.contactEmail}
          </a>
        </div>

        <div className="rounded-xl border border-slate-200 bg-white p-6">
          <h2 className="flex items-center gap-2 text-lg font-bold text-slate-900">
            <ShieldCheck className="h-5 w-5 text-teal-600" /> Code of Conduct Reporting
          </h2>
          <p className="mt-2 text-sm text-slate-600">
            All attendees, mentors, speakers, and partners must follow our Code of Conduct.
          </p>
          <p className="mt-3 text-xs font-semibold uppercase tracking-wide text-slate-500">
            Reporting Email
          </p>
          <a
            href={`mailto:${EVENT.reportingEmail}`}
            className="mt-1 inline-block rounded border border-teal-200 bg-teal-50 px-2.5 py-1.5 font-mono-code text-xs font-semibold text-teal-900 hover:bg-teal-100"
          >
            {EVENT.reportingEmail}
          </a>
          <p className="mt-3 text-sm">
            <Link href="/code-of-conduct/" className="font-semibold text-blue-700 hover:underline">
              Read Code of Conduct &amp; Reporting Procedure &rarr;
            </Link>
          </p>
        </div>
      </section>
    </div>
  );
}
