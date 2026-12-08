import fs from "node:fs";
import path from "node:path";
import { getDocument } from "./node_modules/pdfjs-dist/legacy/build/pdf.mjs";

const pdfArg = process.argv[2];
if (!pdfArg) {
  console.error("Usage: node verify/pdfjs-harness/extract.mjs <pdf-path>");
  process.exit(2);
}

const absPath = path.resolve(pdfArg);
const data = new Uint8Array(fs.readFileSync(absPath));
const loadingTask = getDocument({
  data,
  verbosity: 0,
  isEvalSupported: false,
  useSystemFonts: false,
});

const doc = await loadingTask.promise;
const page = await doc.getPage(1);
const textContent = await page.getTextContent({ includeMarkedContent: false });
const items = textContent.items.map((item) => ({
  str: item.str ?? "",
  width: item.width ?? 0,
  height: item.height ?? 0,
  transform: item.transform ?? [],
  fontName: item.fontName ?? null,
  hasEOL: Boolean(item.hasEOL),
}));
const joined = items.map((i) => i.str + (i.hasEOL ? "\n" : "")).join("");

console.log(
  JSON.stringify(
    {
      path: path.basename(absPath),
      numPages: doc.numPages,
      page1ItemCount: items.length,
      page1JoinedSample: joined.slice(0, 400),
      itemsSample: items.slice(0, 60),
    },
    null,
    2
  )
);
await loadingTask.destroy();
