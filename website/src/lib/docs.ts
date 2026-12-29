import fs from "node:fs";
import path from "node:path";

const DOCS_DIR = path.resolve(process.cwd(), "..", "docs");

/** Read a Markdown document directly from the repository docs/ folder at build time. */
export function readDoc(relativePath: string): string {
  const fullPath = path.join(DOCS_DIR, relativePath);
  return fs.readFileSync(fullPath, "utf-8");
}
