import type { Metadata } from "next";
import "./globals.css";
import { Navbar } from "@/components/Navbar";
import { Footer } from "@/components/Footer";
import { EVENT } from "@/lib/event";

export const metadata: Metadata = {
  title: {
    default: `${EVENT.name} — ${EVENT.organiser}`,
    template: `%s | ${EVENT.name}`,
  },
  description:
    "A one-day, in-person, hands-on Python workshop organised by GDG on Campus Zetech. Six hours of practical Python, FastAPI APIs, safe AI applications, and a collaborative Build Challenge.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="flex min-h-screen flex-col bg-[#f8fafc] text-slate-900">
        <Navbar />
        <main className="flex-1">{children}</main>
        <Footer />
      </body>
    </html>
  );
}
