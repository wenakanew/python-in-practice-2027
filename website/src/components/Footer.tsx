import React from "react";
import Link from "next/link";
import { ExternalLink, ShieldCheck, Terminal } from "lucide-react";
import { EVENT } from "@/lib/event";

export function Footer() {
  return (
    <footer className="border-t border-slate-800 bg-[#0b1220] text-slate-300">
      <div className="mx-auto max-w-7xl px-4 py-12 sm:px-6 lg:px-8">
        <div className="grid gap-10 md:grid-cols-4">
          <div className="md:col-span-2">
            <div className="flex items-center gap-2 text-white">
              <Terminal className="h-5 w-5 text-teal-400" />
              <span className="text-base font-bold">{EVENT.name}</span>
            </div>
            <p className="mt-3 max-w-md text-sm leading-relaxed text-slate-400">
              {EVENT.tagline} Organised by {EVENT.organiser}, a student developer community
              at Zetech University.
            </p>
            <p className="mt-3 text-xs leading-relaxed text-slate-500">
              {EVENT.brandingDisclaimer}
            </p>
          </div>

          <div>
            <h3 className="text-xs font-semibold uppercase tracking-wider text-slate-400">
              Event
            </h3>
            <ul className="mt-3 space-y-2 text-sm">
              <li><Link href="/about/" className="hover:text-sky-300">About</Link></li>
              <li><Link href="/agenda/" className="hover:text-sky-300">Full Agenda</Link></li>
              <li><Link href="/curriculum/" className="hover:text-sky-300">Curriculum</Link></li>
              <li><Link href="/speakers/" className="hover:text-sky-300">Speakers &amp; Mentors</Link></li>
              <li><Link href="/sponsorship/" className="hover:text-sky-300">Sponsorship Prospectus</Link></li>
            </ul>
          </div>

          <div>
            <h3 className="text-xs font-semibold uppercase tracking-wider text-slate-400">
              Participants
            </h3>
            <ul className="mt-3 space-y-2 text-sm">
              <li><Link href="/resources/" className="hover:text-sky-300">Resources &amp; Downloads</Link></li>
              <li>
                <Link href="/code-of-conduct/" className="inline-flex items-center gap-1.5 hover:text-teal-300">
                  <ShieldCheck className="h-3.5 w-3.5" /> Code of Conduct
                </Link>
              </li>
              <li><Link href="/register/" className="hover:text-sky-300">Contact &amp; Registration</Link></li>
              <li>
                <a
                  href={EVENT.registrationUrl}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="inline-flex items-center gap-1 text-teal-300 hover:underline"
                >
                  GDG Event Page <ExternalLink className="h-3 w-3" />
                </a>
              </li>
            </ul>
          </div>
        </div>

        <div className="mt-10 flex flex-col items-start justify-between gap-3 border-t border-slate-800 pt-6 text-xs text-slate-500 sm:flex-row sm:items-center">
          <p>{EVENT.date} &middot; {EVENT.time} &middot; {EVENT.venue} (proposed)</p>
          <p>Open learning materials licensed under MIT.</p>
        </div>
      </div>
    </footer>
  );
}
