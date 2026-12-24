import { useEffect, useState } from "react";

interface DateOfBirthInputProps {
  value: string; // ISO YYYY-MM-DD
  onChange: (isoDate: string) => void;
  minYear?: number;
  maxYear?: number;
}

const MONTHS = [
  { num: 1, label: "Jan" },
  { num: 2, label: "Feb" },
  { num: 3, label: "Mar" },
  { num: 4, label: "Apr" },
  { num: 5, label: "May" },
  { num: 6, label: "Jun" },
  { num: 7, label: "Jul" },
  { num: 8, label: "Aug" },
  { num: 9, label: "Sep" },
  { num: 10, label: "Oct" },
  { num: 11, label: "Nov" },
  { num: 12, label: "Dec" },
];

function parseIso(value: string): { year: string; month: number; day: string } {
  const match = /^(\d{4})-(\d{2})-(\d{2})$/.exec(value.trim());
  if (!match) {
    return { year: "1990", month: 1, day: "1" };
  }
  return {
    year: match[1],
    month: Math.min(12, Math.max(1, Number.parseInt(match[2], 10))),
    day: String(Number.parseInt(match[3], 10)),
  };
}

function daysInMonth(year: number, month: number): number {
  return new Date(year, month, 0).getDate();
}

function formatIso(year: number, month: number, day: number): string {
  const maxDay = daysInMonth(year, month);
  const clampedDay = Math.min(maxDay, Math.max(1, day));
  return `${String(year).padStart(4, "0")}-${String(month).padStart(2, "0")}-${String(
    clampedDay
  ).padStart(2, "0")}`;
}

export function DateOfBirthInput({
  value,
  onChange,
  minYear = 1900,
  maxYear = 2026,
}: DateOfBirthInputProps) {
  const parsed = parseIso(value);
  const [month, setMonth] = useState<number>(parsed.month);
  const [dayText, setDayText] = useState<string>(parsed.day);
  const [yearText, setYearText] = useState<string>(parsed.year);

  useEffect(() => {
    const next = parseIso(value);
    setMonth(next.month);
    setDayText(next.day);
    setYearText(next.year);
  }, [value]);

  const tryCommit = (nextYearText: string, nextMonth: number, nextDayText: string) => {
    const y = Number.parseInt(nextYearText, 10);
    const d = Number.parseInt(nextDayText, 10);
    if (
      nextYearText.length === 4 &&
      !Number.isNaN(y) &&
      y >= minYear &&
      y <= maxYear &&
      !Number.isNaN(d) &&
      d >= 1 &&
      d <= 31
    ) {
      onChange(formatIso(y, nextMonth, d));
    }
  };

  const handleBlur = () => {
    const fallback = parseIso(value);
    const parsedYear = Number.parseInt(yearText, 10);
    const y =
      !Number.isNaN(parsedYear) && parsedYear >= minYear && parsedYear <= maxYear
        ? parsedYear
        : Number.parseInt(fallback.year, 10);
    const parsedDay = Number.parseInt(dayText, 10);
    const maxDay = daysInMonth(y, month);
    const d = !Number.isNaN(parsedDay) ? Math.min(maxDay, Math.max(1, parsedDay)) : 1;
    setYearText(String(y));
    setDayText(String(d));
    onChange(formatIso(y, month, d));
  };

  return (
    <div className="dob-group">
      <select
        aria-label="Birth month"
        value={month}
        onChange={(e) => {
          const nextMonth = Number.parseInt(e.target.value, 10);
          setMonth(nextMonth);
          tryCommit(yearText, nextMonth, dayText);
        }}
      >
        {MONTHS.map((m) => (
          <option key={m.num} value={m.num}>
            {m.label}
          </option>
        ))}
      </select>
      <input
        type="text"
        inputMode="numeric"
        aria-label="Birth day"
        placeholder="DD"
        maxLength={2}
        className="dob-day"
        value={dayText}
        onBlur={handleBlur}
        onChange={(e) => {
          const digits = e.target.value.replace(/\D/g, "").slice(0, 2);
          setDayText(digits);
          tryCommit(yearText, month, digits);
        }}
      />
      <input
        type="text"
        inputMode="numeric"
        aria-label="Birth year"
        placeholder="YYYY"
        maxLength={4}
        className="dob-year"
        value={yearText}
        onBlur={handleBlur}
        onChange={(e) => {
          const digits = e.target.value.replace(/\D/g, "").slice(0, 4);
          setYearText(digits);
          tryCommit(digits, month, dayText);
        }}
      />
    </div>
  );
}
