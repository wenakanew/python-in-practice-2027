export const EVENT = {
  name: "Python in Practice 2027",
  tagline:
    "Building with Python, exploring AI and connecting the next generation of developers.",
  organiser: "GDG on Campus Zetech",
  date: "Friday, June 18, 2027",
  time: "8:00 AM – 5:00 PM EAT",
  timezone: "East Africa Time (UTC+3)",
  venue: "Zetech University, Ruiru, Kiambu County, Kenya",
  venueStatus: "Proposed venue — subject to confirmation",
  expectedParticipants: 60,
  plannedMentors: 6,
  mentorRatio: "10:1",
  technicalHours: 6,
  registrationUrl:
    "https://gdg.community.dev/events/details/google-gdg-on-campus-zetech-university-ruiru-kenya-presents-python-in-practice-2027/",
  contactEmailPlaceholder: "[INSERT CONFIRMED ORGANISER EMAIL ADDRESS]",
  reportingEmailPlaceholder: "[INSERT CONFIRMED REPORTING EMAIL ADDRESS]",
  brandingDisclaimer:
    "GDG on Campus Zetech is the event organiser. Google is not funding, sponsoring, or officially endorsing this particular event. Contributors from Microsoft, Google, Google Developer Experts, Microsoft Developer Advocates, industry engineering teams, and the Python community are potential invited contributors whose participation is not yet confirmed.",
} as const;

export interface AgendaItem {
  time: string;
  title: string;
  duration: string;
  kind: "Hands-On" | "Break" | "Logistics" | "Plenary" | "Panel";
  description: string;
}

export const AGENDA: AgendaItem[] = [
  {
    time: "8:00 – 8:45 AM",
    title: "Registration, Check-in & Networking",
    duration: "45 min",
    kind: "Logistics",
    description:
      "Participant registration, welcome packs, refreshments, networking, and technical setup.",
  },
  {
    time: "8:45 – 9:00 AM",
    title: "Opening Remarks",
    duration: "15 min",
    kind: "Plenary",
    description:
      "Welcome from organisers, introduction to the event, objectives, and Code of Conduct.",
  },
  {
    time: "9:00 – 9:15 AM",
    title: "The Python Ecosystem: Beyond the Basics",
    duration: "15 min",
    kind: "Plenary",
    description:
      "Lightning introduction to Python in software development, automation, cloud, data science, and AI.",
  },
  {
    time: "9:15 – 10:45 AM",
    title: "Session 1: Python Under the Hood – Live Coding & Modern Development",
    duration: "90 min",
    kind: "Hands-On",
    description:
      "Python language features, clean code, debugging, performance, virtual environments, dependency management, and interactive coding exercises.",
  },
  {
    time: "10:45 – 11:00 AM",
    title: "Coffee & Networking Break",
    duration: "15 min",
    kind: "Break",
    description: "Refreshments and networking.",
  },
  {
    time: "11:00 AM – 12:30 PM",
    title: "Session 2: From Code to Production – Building Real-World APIs",
    duration: "90 min",
    kind: "Hands-On",
    description:
      "Live backend development, REST APIs, FastAPI, HTTP, JSON, validation, database integration concepts, testing, and API documentation.",
  },
  {
    time: "12:30 – 1:15 PM",
    title: "Lunch & Networking",
    duration: "45 min",
    kind: "Break",
    description: "Lunch and informal networking.",
  },
  {
    time: "1:15 – 2:45 PM",
    title: "Session 3: Python Meets AI – Building Intelligent Applications",
    duration: "90 min",
    kind: "Hands-On",
    description:
      "Python AI ecosystem, data preparation, model integration, intelligent application development, and responsible AI considerations.",
  },
  {
    time: "2:45 – 3:00 PM",
    title: "Refreshment Break",
    duration: "15 min",
    kind: "Break",
    description: "Short break.",
  },
  {
    time: "3:00 – 4:30 PM",
    title: "Session 4: The Python Build Challenge – From Idea to Working Prototype",
    duration: "90 min",
    kind: "Hands-On",
    description:
      "Participants collaborate in teams to develop working Python prototypes with mentor support.",
  },
  {
    time: "4:30 – 4:55 PM",
    title: "Developer Spotlight: Building Beyond the Classroom",
    duration: "25 min",
    kind: "Panel",
    description:
      "Panel with invited Python practitioners, software engineers, AI professionals, and developer advocates (subject to confirmation).",
  },
  {
    time: "4:55 – 5:00 PM",
    title: "Closing Remarks",
    duration: "5 min",
    kind: "Plenary",
    description: "Acknowledgements, feedback, and closing.",
  },
];

export interface SessionMeta {
  slug: string;
  number: string;
  title: string;
  subtitle: string;
  time: string;
  duration: string;
  docFile: string;
  codeFolder: string;
  slidesPdf: string;
  highlights: string[];
}

export const SESSIONS: SessionMeta[] = [
  {
    slug: "session-01-python-under-the-hood",
    number: "01",
    title: "Python Under the Hood",
    subtitle: "Live Coding & Modern Development",
    time: "9:15 – 10:45 AM EAT",
    duration: "90 min",
    docFile: "curriculum/session-01-python-under-the-hood.md",
    codeFolder: "curriculum/session-01/",
    slidesPdf: "/downloads/session-01-slides.pdf",
    highlights: ["Modular refactoring", "Type hints & errors", "pytest & venv", "Big-O benchmark"],
  },
  {
    slug: "session-02-python-apis",
    number: "02",
    title: "From Code to Production",
    subtitle: "Building Real-World APIs with FastAPI",
    time: "11:00 AM – 12:30 PM EAT",
    duration: "90 min",
    docFile: "curriculum/session-02-python-apis.md",
    codeFolder: "curriculum/session-02/",
    slidesPdf: "/downloads/session-02-slides.pdf",
    highlights: ["HTTP & REST design", "Pydantic validation", "Swagger UI /docs", "TestClient suite"],
  },
  {
    slug: "session-03-python-ai",
    number: "03",
    title: "Python Meets AI",
    subtitle: "Building Intelligent Applications",
    time: "1:15 – 2:45 PM EAT",
    duration: "90 min",
    docFile: "curriculum/session-03-python-ai.md",
    codeFolder: "curriculum/session-03/",
    slidesPdf: "/downloads/session-03-slides.pdf",
    highlights: ["Provider adapter", "Zero API key mock", "Safe fallbacks", "Responsible AI"],
  },
  {
    slug: "session-04-build-challenge",
    number: "04",
    title: "The Python Build Challenge",
    subtitle: "From Idea to Working Prototype",
    time: "3:00 – 4:30 PM EAT",
    duration: "90 min",
    docFile: "curriculum/session-04-build-challenge.md",
    codeFolder: "curriculum/session-04/",
    slidesPdf: "/downloads/session-04-slides.pdf",
    highlights: ["Teams of 5–8", "6 practical themes", "Automated checks", "Mentor feedback"],
  },
];

export const BUDGET_ITEMS = [
  { item: "Meals and refreshments", amount: 600, note: "Coffee/snacks, lunch, and afternoon refreshments" },
  { item: "Venue and facilities", amount: 250, note: "Proposed room setup, AV/projector, and seating" },
  { item: "Internet and technical support", amount: 150, note: "Workshop connectivity and technical backup" },
  { item: "Printed learning materials", amount: 100, note: "Reference sheets, canvases, and feedback forms" },
  { item: "Accessibility", amount: 150, note: "Accommodations and inclusive participation support" },
  { item: "Workshop logistics and instructional support", amount: 250, note: "Supplies, power strips, and facilitation needs" },
  { item: "Panel and event documentation", amount: 300, note: "Recap documentation and consented recordings" },
] as const;

export const SPONSORSHIP_TIERS = [
  {
    name: "Community Supporter",
    range: "USD 100–199",
    benefits: [
      "Name listed on the event partner acknowledgement page.",
      "Mention in the post-event thank-you message.",
      "Recognition as a community supporter.",
    ],
  },
  {
    name: "Supporting Partner",
    range: "USD 200–399",
    benefits: [
      "All Community Supporter benefits.",
      "Name or logo on selected digital materials, subject to permission.",
      "Recognition in the post-event recap.",
    ],
  },
  {
    name: "Programme Partner",
    range: "USD 400–699",
    benefits: [
      "All Supporting Partner benefits.",
      "Opportunity to nominate a relevant technical contributor or mentor, subject to programme fit and confirmation.",
      "Recognition in selected programme materials.",
    ],
  },
  {
    name: "Lead Partner",
    range: "USD 700+",
    benefits: [
      "Prominent acknowledgement on selected event materials.",
      "Opportunity to discuss a relevant technical demonstration or contribution.",
      "Recognition in the post-event report.",
    ],
  },
] as const;

export const DOWNLOADS = [
  {
    title: "Detailed Technical Curriculum",
    file: "/downloads/python-in-practice-2027-detailed-curriculum.pdf",
    meta: "PDF · A4 · 22 pages · Cover + Table of Contents",
    description: "Complete 6-hour syllabus, lesson plans, labs, expected outputs, challenge brief, and rubric.",
  },
  {
    title: "Combined Participant Workbook",
    file: "/downloads/python-in-practice-2027-participant-workbook.pdf",
    meta: "PDF · A4 · 15 pages · All 4 Sessions",
    description: "Setup checklist, step-by-step exercises, planning canvas, and troubleshooting guide.",
  },
  {
    title: "Facilitator & Mentor Guide",
    file: "/downloads/python-in-practice-2027-facilitator-guide.pdf",
    meta: "PDF · A4 · 16 pages · Instructor Packet",
    description: "Mentor handbook, minute-by-minute teaching plans, rubric, and Code of Conduct reporting workflow.",
  },
  {
    title: "Sponsorship Prospectus",
    file: "/downloads/python-in-practice-2027-sponsorship-prospectus.pdf",
    meta: "PDF · A4 · 10 pages · Partner Overview",
    description: "Event overview, audience, proposed tiers, USD 1,800 planning budget, FAQ, and transparency commitments.",
  },
  {
    title: "Full Event Agenda",
    file: "/downloads/python-in-practice-2027-full-event-agenda.pdf",
    meta: "PDF · A4 · 8 pages · Day Schedule",
    description: "Complete timetable from 8:00 AM to 5:00 PM EAT, contributor status, and Code of Conduct.",
  },
] as const;
