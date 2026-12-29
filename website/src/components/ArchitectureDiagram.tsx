import React from "react";

export function LearningTrackDiagram() {
  const steps = [
    { num: "01", title: "Clean Python", sub: "90 min · pytest & types", color: "#38bdf8" },
    { num: "02", title: "FastAPI REST", sub: "90 min · Pydantic & HTTP", color: "#2dd4bf" },
    { num: "03", title: "Safe AI Apps", sub: "90 min · Adapter & HITL", color: "#60a5fa" },
    { num: "04", title: "Build Challenge", sub: "90 min · Team prototype", color: "#14b8a6" },
  ];

  return (
    <div className="rounded-xl border border-slate-800 bg-[#0f172a] p-5 sm:p-6">
      <div className="mb-3 flex items-center justify-between text-[11px] font-semibold uppercase tracking-widest text-slate-400">
        <span>6-Hour Hands-On Learning Progression</span>
        <span className="font-mono-code text-teal-400">4 × 90 min = 360 min</span>
      </div>
      <svg
        viewBox="0 0 880 124"
        className="w-full"
        role="img"
        aria-label="Workshop progression from Clean Python to FastAPI REST, Safe AI Apps, and Build Challenge"
      >
        {steps.map((s, idx) => {
          const x = idx * 224;
          return (
            <g key={s.num}>
              <rect
                x={x + 4}
                y={10}
                width={196}
                height={102}
                rx={10}
                fill="#132038"
                stroke={s.color}
                strokeWidth="1.5"
              />
              <text
                x={x + 20}
                y={38}
                fill={s.color}
                fontSize="12"
                fontWeight="700"
                fontFamily="monospace"
              >
                SESSION {s.num}
              </text>
              <text
                x={x + 20}
                y={66}
                fill="#f8fafc"
                fontSize="16"
                fontWeight="700"
                fontFamily="system-ui, sans-serif"
              >
                {s.title}
              </text>
              <text
                x={x + 20}
                y={90}
                fill="#94a3b8"
                fontSize="12"
                fontFamily="system-ui, sans-serif"
              >
                {s.sub}
              </text>
              {idx < steps.length - 1 && (
                <path
                  d={`M ${x + 204} 61 L ${x + 224} 61 M ${x + 216} 55 L ${x + 223} 61 L ${x + 216} 67`}
                  stroke="#64748b"
                  strokeWidth="2"
                  fill="none"
                  strokeLinecap="round"
                  strokeLinejoin="round"
                />
              )}
            </g>
          );
        })}
      </svg>
    </div>
  );
}
