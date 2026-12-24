import { useEffect, useState } from "react";

interface GuardedInputProps {
  value: string;
  onValidChange: (value: string) => void;
  isValid: (draft: string) => boolean;
  hint: string;
  placeholder?: string;
  maxLength?: number;
  transform?: (raw: string) => string;
}

/** Keeps draft text locally while typing so partial SSN/EIN/state edits never trigger backend validation errors. */
export function GuardedInput({
  value,
  onValidChange,
  isValid,
  hint,
  placeholder,
  maxLength,
  transform,
}: GuardedInputProps) {
  const [draft, setDraft] = useState(value);
  const [focused, setFocused] = useState(false);

  useEffect(() => {
    if (!focused) {
      setDraft(value);
    }
  }, [value, focused]);

  const valid = isValid(draft);

  return (
    <div>
      <input
        type="text"
        value={draft}
        placeholder={placeholder}
        maxLength={maxLength}
        style={valid ? undefined : { borderColor: "#f59e0b" }}
        onFocus={() => setFocused(true)}
        onBlur={() => {
          setFocused(false);
          if (!isValid(draft)) {
            setDraft(value);
          }
        }}
        onChange={(e) => {
          const next = transform ? transform(e.target.value) : e.target.value;
          setDraft(next);
          if (isValid(next)) {
            onValidChange(next);
          }
        }}
      />
      {!valid && (
        <div style={{ fontSize: "0.74rem", color: "#b45309", marginTop: "0.18rem" }}>{hint}</div>
      )}
    </div>
  );
}
