"use client";

import React, { useState } from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { Menu, Terminal, X } from "lucide-react";
import { EVENT } from "@/lib/event";

const NAV_LINKS = [
  { href: "/about/", label: "About" },
  { href: "/agenda/", label: "Agenda" },
  { href: "/curriculum/", label: "Curriculum" },
  { href: "/speakers/", label: "Speakers & Mentors" },
  { href: "/resources/", label: "Resources" },
  { href: "/sponsorship/", label: "Sponsorship" },
];

export function Navbar() {
  const pathname = usePathname();
  const [open, setOpen] = useState(false);

  return (
    <header className="sticky top-0 z-50 border-b border-slate-800 bg-[#0b1220]/95 backdrop-blur">
      <div className="mx-auto flex max-w-7xl items-center justify-between px-4 py-3.5 sm:px-6 lg:px-8">
        <Link href="/" className="flex items-center gap-2.5 text-white">
          <span className="flex h-8 w-8 items-center justify-center rounded-md bg-teal-500/15 ring-1 ring-teal-400/40">
            <Terminal className="h-4 w-4 text-teal-300" />
          </span>
          <span className="flex flex-col leading-tight">
            <span className="text-sm font-bold tracking-tight">Python in Practice 2027</span>
            <span className="text-[10px] font-medium uppercase tracking-widest text-slate-400">
              {EVENT.organiser}
            </span>
          </span>
        </Link>

        <nav className="hidden items-center gap-1 lg:flex" aria-label="Primary navigation">
          {NAV_LINKS.map((link) => {
            const active = pathname === link.href || pathname.startsWith(link.href);
            return (
              <Link
                key={link.href}
                href={link.href}
                className={`rounded-md px-3 py-1.5 text-sm font-medium transition-colors ${
                  active
                    ? "bg-slate-800 text-sky-300"
                    : "text-slate-300 hover:bg-slate-800/60 hover:text-white"
                }`}
              >
                {link.label}
              </Link>
            );
          })}
          <Link
            href="/register/"
            className="ml-3 rounded-md bg-teal-500 px-3.5 py-1.5 text-sm font-semibold text-slate-950 transition-colors hover:bg-teal-400"
          >
            Register
          </Link>
        </nav>

        <button
          type="button"
          className="inline-flex items-center justify-center rounded-md p-2 text-slate-300 hover:bg-slate-800 hover:text-white lg:hidden"
          onClick={() => setOpen((v) => !v)}
          aria-expanded={open}
          aria-label="Toggle navigation menu"
        >
          {open ? <X className="h-5 w-5" /> : <Menu className="h-5 w-5" />}
        </button>
      </div>

      {open && (
        <div className="border-t border-slate-800 bg-[#0b1220] px-4 py-3 lg:hidden">
          <div className="flex flex-col gap-1">
            {NAV_LINKS.map((link) => (
              <Link
                key={link.href}
                href={link.href}
                onClick={() => setOpen(false)}
                className="rounded-md px-3 py-2 text-sm font-medium text-slate-200 hover:bg-slate-800"
              >
                {link.label}
              </Link>
            ))}
            <Link
              href="/code-of-conduct/"
              onClick={() => setOpen(false)}
              className="rounded-md px-3 py-2 text-sm font-medium text-slate-200 hover:bg-slate-800"
            >
              Code of Conduct
            </Link>
            <Link
              href="/register/"
              onClick={() => setOpen(false)}
              className="mt-2 rounded-md bg-teal-500 px-3 py-2 text-center text-sm font-semibold text-slate-950"
            >
              Register / Contact
            </Link>
          </div>
        </div>
      )}
    </header>
  );
}
