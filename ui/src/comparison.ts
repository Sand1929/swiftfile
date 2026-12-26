import type { ComparisonLine } from "./types/swiftfile";

// Parse decimal digits directly so even large amounts and one-cent differences are exact.
export function parseCents(raw: string): bigint | null {
  let text = raw.trim().replace(/^−/, "-");
  if (text.startsWith("(") && text.endsWith(")")) {
    text = "-" + text.slice(1, -1).trim();
  }
  const match = /^([+-]?)\$?(\d+|\d{1,3}(?:,\d{3})+)(?:\.(\d{1,2}))?$/.exec(text);
  if (!match) return null;
  const cents = BigInt(match[2].replaceAll(",", "") + (match[3] ?? "").padEnd(2, "0"));
  return match[1] === "-" ? -cents : cents;
}

export function money(cents: bigint, signed = false): string {
  const abs = cents < 0n ? -cents : cents;
  const sign = cents < 0n ? "−" : signed && cents > 0n ? "+" : "";
  const fraction = abs % 100n;
  return `${sign}$${(abs / 100n).toLocaleString("en-US")}${
    fraction ? "." + String(fraction).padStart(2, "0") : ""
  }`;
}

export function compareLine(line: ComparisonLine, entry: string) {
  const output = line.amount === null ? null : parseCents(line.amount);
  const filed = parseCents(entry);
  const difference = output !== null && filed !== null ? output - filed : null;
  const status = !entry.trim() ? "empty"
    : filed === null ? "invalid"
    : difference === null ? "missing"
    : difference === 0n ? "match" : "different";
  return { line, entry, output, difference, status };
}
