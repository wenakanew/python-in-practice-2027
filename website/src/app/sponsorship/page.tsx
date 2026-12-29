import type { Metadata } from "next";
import { CheckCircle2, Download, ShieldCheck } from "lucide-react";
import { StatusBadge } from "@/components/StatusBadge";
import { BUDGET_ITEMS, EVENT, SPONSORSHIP_TIERS } from "@/lib/event";

export const metadata: Metadata = {
  title: "Sponsorship Prospectus",
};

const IN_KIND = [
  "Venue and facilities",
  "Internet / backup connectivity",
  "Refreshments and meals",
  "Printing and learning materials",
  "Technical mentorship",
  "Temporary laptop or equipment access",
  "Relevant technical demonstrations",
];

const totalBudget = BUDGET_ITEMS.reduce((acc, row) => acc + row.amount, 0);

export default function SponsorshipPage() {
  return (
    <div className="mx-auto max-w-6xl px-4 py-12 sm:px-6 lg:px-8">
      <div className="flex flex-col justify-between gap-4 sm:flex-row sm:items-end">
        <div>
          <p className="text-xs font-semibold uppercase tracking-widest text-teal-700">
            Partner With GDG on Campus Zetech
          </p>
          <h1 className="mt-1 text-3xl font-bold tracking-tight text-slate-900">
            Sponsorship Prospectus
          </h1>
          <p className="mt-2 max-w-2xl text-sm leading-6 text-slate-600">
            Support practical Python education for approximately{" "}
            <strong>{EVENT.expectedParticipants} university students and emerging developers</strong>{" "}
            on {EVENT.date}.
          </p>
        </div>
        <a
          href="/downloads/python-in-practice-2027-sponsorship-prospectus.pdf"
          className="inline-flex w-fit items-center gap-2 rounded-md bg-[#0b1220] px-4 py-2.5 text-sm font-semibold text-white hover:bg-slate-800"
        >
          <Download className="h-4 w-4 text-teal-300" /> Download Prospectus PDF
        </a>
      </div>

      {/* Funding Plan & Transparency banner */}
      <section className="mt-8 grid gap-4 md:grid-cols-3">
        <div className="rounded-xl border border-slate-200 bg-white p-5">
          <p className="text-xs font-semibold uppercase tracking-wider text-slate-500">
            Total Estimated Budget
          </p>
          <p className="mt-1 text-3xl font-bold text-slate-900">
            USD {totalBudget.toLocaleString()}
          </p>
          <p className="mt-1 text-xs text-slate-500">Estimates pending vendor quotations</p>
        </div>
        <div className="rounded-xl border border-blue-200 bg-blue-50/60 p-5">
          <p className="text-xs font-semibold uppercase tracking-wider text-blue-800">
            Proposed PSF Grant Request
          </p>
          <p className="mt-1 text-3xl font-bold text-blue-950">USD 1,500</p>
          <p className="mt-1 text-xs text-blue-800">Proposed application</p>
        </div>
        <div className="rounded-xl border border-amber-200 bg-amber-50/60 p-5">
          <p className="text-xs font-semibold uppercase tracking-wider text-amber-800">
            Additional Support Explored
          </p>
          <p className="mt-1 text-3xl font-bold text-amber-950">USD 300</p>
          <p className="mt-1 text-xs font-semibold text-amber-800">
            Prospective — NOT yet secured
          </p>
        </div>
      </section>

      {/* Budget table */}
      <section className="mt-10">
        <h2 className="text-2xl font-bold text-slate-900">Proposed Planning Budget (USD)</h2>
        <div className="mt-4 overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm">
          <div className="overflow-x-auto">
            <table className="min-w-full divide-y divide-slate-200 text-left text-sm">
              <thead className="bg-[#0b1220] text-xs font-semibold uppercase tracking-wider text-slate-200">
                <tr>
                  <th className="px-5 py-3.5">Budget Line Item</th>
                  <th className="px-5 py-3.5">Purpose</th>
                  <th className="px-5 py-3.5 text-right">Amount (USD)</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-200">
                {BUDGET_ITEMS.map((row) => (
                  <tr key={row.item}>
                    <td className="px-5 py-3 font-medium text-slate-900">{row.item}</td>
                    <td className="px-5 py-3 text-xs text-slate-600">{row.note}</td>
                    <td className="px-5 py-3 text-right font-mono-code font-semibold text-slate-900">
                      {row.amount.toLocaleString()}
                    </td>
                  </tr>
                ))}
                <tr className="bg-slate-50 font-bold">
                  <td className="px-5 py-3.5 text-slate-900">TOTAL</td>
                  <td className="px-5 py-3.5 text-xs font-normal text-slate-600">
                    All figures are planning estimates pending actual quotations
                  </td>
                  <td className="px-5 py-3.5 text-right font-mono-code text-base text-[#0b1220]">
                    {totalBudget.toLocaleString()}
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </section>

      {/* Sponsorship tiers */}
      <section className="mt-12">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <h2 className="text-2xl font-bold text-slate-900">Proposed Sponsorship Tiers</h2>
          <StatusBadge variant="prospective">Proposed — Not Existing Commitments</StatusBadge>
        </div>
        <div className="mt-5 grid gap-5 md:grid-cols-2 lg:grid-cols-4">
          {SPONSORSHIP_TIERS.map((tier) => (
            <div
              key={tier.name}
              className="flex flex-col rounded-xl border border-slate-200 bg-white p-5 shadow-sm"
            >
              <h3 className="text-base font-bold text-slate-900">{tier.name}</h3>
              <p className="mt-1 font-mono-code text-lg font-bold text-teal-700">
                {tier.range}
              </p>
              <ul className="mt-4 space-y-2 text-xs leading-5 text-slate-700">
                {tier.benefits.map((b) => (
                  <li key={b} className="flex items-start gap-2">
                    <CheckCircle2 className="mt-0.5 h-3.5 w-3.5 shrink-0 text-teal-600" />
                    <span>{b}</span>
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </div>
      </section>

      {/* In-kind + Transparency */}
      <section className="mt-12 grid gap-6 lg:grid-cols-2">
        <div className="rounded-xl border border-slate-200 bg-white p-6">
          <h2 className="text-xl font-bold text-slate-900">In-Kind Contributions</h2>
          <p className="mt-2 text-sm text-slate-600">
            In addition to monetary support, partners can contribute directly:
          </p>
          <ul className="mt-4 grid gap-2 sm:grid-cols-2">
            {IN_KIND.map((item) => (
              <li
                key={item}
                className="rounded-md border border-slate-200 bg-slate-50 px-3 py-2 text-sm text-slate-800"
              >
                {item}
              </li>
            ))}
          </ul>
        </div>

        <div className="rounded-xl border border-slate-200 bg-white p-6">
          <h2 className="flex items-center gap-2 text-xl font-bold text-slate-900">
            <ShieldCheck className="h-5 w-5 text-blue-600" /> Transparency Commitments
          </h2>
          <ul className="mt-3 list-disc space-y-2 pl-5 text-sm leading-6 text-slate-700">
            <li>Budget figures are planning estimates, not finalised quotations.</li>
            <li>Prospective sponsorships (including USD 300) are not confirmed.</li>
            <li>Grant funds and contributions will be fully accounted for with receipts.</li>
            <li><strong>No participant personal data</strong> is ever shared with sponsors.</li>
            <li>Sponsorship does not guarantee speaking slots or recruitment access.</li>
            <li>Photography and recordings require appropriate participant consent.</li>
          </ul>
        </div>
      </section>

      {/* Contact Placeholder */}
      <section className="mt-10 rounded-xl bg-[#0b1220] p-7 text-white">
        <h2 className="text-lg font-bold">Partnership Contact</h2>
        <p className="mt-2 text-sm text-slate-300">
          Organiser: <strong>{EVENT.organiser}</strong> &middot; Partnership email:{" "}
          <a
            href={`mailto:${EVENT.contactEmail}`}
            className="rounded bg-slate-800 px-2 py-0.5 font-mono-code text-xs text-teal-300 hover:text-teal-200 hover:underline"
          >
            {EVENT.contactEmail}
          </a>
        </p>
      </section>
    </div>
  );
}
