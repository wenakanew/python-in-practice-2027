import React from "react";

type Variant = "confirmed" | "prospective" | "open" | "handson" | "neutral";

const STYLES: Record<Variant, string> = {
  confirmed: "bg-emerald-50 text-emerald-800 border-emerald-200",
  prospective: "bg-amber-50 text-amber-800 border-amber-200",
  open: "bg-sky-50 text-sky-800 border-sky-200",
  handson: "bg-teal-50 text-teal-800 border-teal-200",
  neutral: "bg-slate-100 text-slate-700 border-slate-200",
};

export function StatusBadge({
  variant,
  children,
}: {
  variant: Variant;
  children: React.ReactNode;
}) {
  return (
    <span
      className={`inline-flex items-center rounded-full border px-2.5 py-0.5 text-xs font-semibold tracking-wide ${STYLES[variant]}`}
    >
      {children}
    </span>
  );
}
