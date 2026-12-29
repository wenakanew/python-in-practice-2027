import type { Metadata } from "next";
import { Download } from "lucide-react";
import { StatusBadge } from "@/components/StatusBadge";
import { AGENDA, EVENT } from "@/lib/event";

export const metadata: Metadata = {
  title: "Full Event Agenda",
};

export default function AgendaPage() {
  return (
    <div className="mx-auto max-w-5xl px-4 py-12 sm:px-6 lg:px-8">
      <div className="flex flex-col justify-between gap-4 sm:flex-row sm:items-end">
        <div>
          <p className="text-xs font-semibold uppercase tracking-widest text-teal-700">
            Official Programme
          </p>
          <h1 className="mt-1 text-3xl font-bold tracking-tight text-slate-900">
            Full Event Agenda
          </h1>
          <p className="mt-2 text-sm text-slate-600">
            {EVENT.date} &middot; {EVENT.time} ({EVENT.timezone}) &middot;{" "}
            {EVENT.venue} <span className="text-amber-700">(proposed)</span>
          </p>
        </div>
        <a
          href="/downloads/python-in-practice-2027-full-event-agenda.pdf"
          className="inline-flex w-fit items-center gap-2 rounded-md bg-[#0b1220] px-4 py-2 text-sm font-semibold text-white hover:bg-slate-800"
        >
          <Download className="h-4 w-4 text-teal-300" /> Download Agenda PDF
        </a>
      </div>

      <div className="mt-6 rounded-lg border border-blue-200 bg-blue-50/70 px-4 py-3 text-sm text-slate-800">
        <strong>Instructional Hours Verification:</strong> Sessions 1–4 deliver exactly{" "}
        <strong>6 hours (360 minutes)</strong> of hands-on Python learning. Registration,
        opening remarks, the lightning intro, breaks, lunch, the panel discussion, and closing
        remarks are <strong>not</strong> counted as hands-on instruction.
      </div>

      <div className="mt-8 overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm">
        <div className="overflow-x-auto">
          <table className="min-w-full divide-y divide-slate-200 text-left text-sm">
            <thead className="bg-[#0b1220] text-xs font-semibold uppercase tracking-wider text-slate-200">
              <tr>
                <th className="px-4 py-3.5 whitespace-nowrap">Time (EAT)</th>
                <th className="px-4 py-3.5">Session &amp; Activities</th>
                <th className="px-4 py-3.5 whitespace-nowrap">Duration</th>
                <th className="px-4 py-3.5 whitespace-nowrap">Type</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-200">
              {AGENDA.map((item) => {
                const isHandsOn = item.kind === "Hands-On";
                return (
                  <tr
                    key={item.time}
                    className={isHandsOn ? "bg-teal-50/40" : "bg-white"}
                  >
                    <td className="px-4 py-4 align-top font-mono-code text-xs font-semibold whitespace-nowrap text-slate-800">
                      {item.time}
                    </td>
                    <td className="px-4 py-4 align-top">
                      <p className={`font-semibold ${isHandsOn ? "text-[#0b1220]" : "text-slate-900"}`}>
                        {item.title}
                      </p>
                      <p className="mt-1 text-xs leading-5 text-slate-600">
                        {item.description}
                      </p>
                    </td>
                    <td className="px-4 py-4 align-top whitespace-nowrap text-xs font-medium text-slate-700">
                      {item.duration}
                    </td>
                    <td className="px-4 py-4 align-top whitespace-nowrap">
                      <StatusBadge
                        variant={
                          isHandsOn
                            ? "handson"
                            : item.kind === "Panel"
                              ? "prospective"
                              : "neutral"
                        }
                      >
                        {item.kind}
                      </StatusBadge>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      </div>

      <div className="mt-8 grid gap-4 sm:grid-cols-4">
        {[
          { label: "Hands-On Technical", value: "360 min (6h 00m)" },
          { label: "Plenary & Check-in", value: "80 min (1h 20m)" },
          { label: "Breaks & Lunch", value: "75 min (1h 15m)" },
          { label: "Practitioner Panel", value: "25 min (prospective)" },
        ].map((stat) => (
          <div key={stat.label} className="rounded-lg border border-slate-200 bg-white p-4">
            <p className="text-xs font-semibold uppercase tracking-wider text-slate-500">
              {stat.label}
            </p>
            <p className="mt-1 text-sm font-bold text-slate-900">{stat.value}</p>
          </div>
        ))}
      </div>
    </div>
  );
}
