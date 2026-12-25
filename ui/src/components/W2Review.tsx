import { useEffect, useRef, useState } from "react";
import { swiftfileApi } from "../ipc/client";
import type { FieldReview, IngestionPayload, TaxReturnInput, W2 } from "../types/swiftfile";
import { W2Fields } from "./W2Fields";

function SourcePage({ path, field }: { path: string; field: FieldReview }) {
  const [copy, setCopy] = useState(0);
  const [zoom, setZoom] = useState(false);
  const [image, setImage] = useState("");
  const [error, setError] = useState(false);
  const viewport = useRef<HTMLDivElement>(null);
  const { page, bbox } = field.sources[copy];

  useEffect(() => {
    let cancelled = false;
    setImage("");
    setError(false);
    swiftfileApi.previewImportPage(path, page).then(
      (png) => { if (!cancelled) setImage(`data:image/png;base64,${png}`); },
      () => { if (!cancelled) setError(true); }
    );
    return () => { cancelled = true; };
  }, [path, page]);

  function center() {
    const el = viewport.current;
    if (!el || !bbox) return;
    el.scrollLeft = (bbox[0] + bbox[2]) / 2 * el.scrollWidth - el.clientWidth / 2;
    el.scrollTop = (bbox[1] + bbox[3]) / 2 * el.scrollHeight - el.clientHeight / 2;
  }
  useEffect(center, [bbox, zoom]);

  return (
    <aside className="w2-preview">
      <div className="btn-row">
        <strong>Page {page}</strong>
        {field.sources.length > 1 && (
          <select value={copy} aria-label="Source copy" onChange={(e) => setCopy(+e.target.value)}>
            {field.sources.map((s, i) => (
              <option key={i} value={i}>Copy {i + 1} · p. {s.page}</option>
            ))}
          </select>
        )}
        <button type="button" className="btn" onClick={() => setZoom(!zoom)}>
          {zoom ? "Fit" : "Zoom in"}
        </button>
      </div>
      <div ref={viewport} className="w2-viewport">
        {error ? <p className="alert warning">Preview unavailable. Check the original PDF.</p>
          : image ? (
            <div style={{ position: "relative", width: zoom ? "220%" : "100%" }}>
              <img onLoad={center} src={image} alt={`Original W-2, page ${page}`} />
              {bbox && <div className="w2-highlight" style={{
                left: `${bbox[0] * 100}%`, top: `${bbox[1] * 100}%`,
                width: `${(bbox[2] - bbox[0]) * 100}%`, height: `${(bbox[3] - bbox[1]) * 100}%`,
              }} />}
            </div>
          ) : <p>Loading preview…</p>}
      </div>
      <small>Focus a field to see its source. “Copies agree” means the values match across copies.</small>
    </aside>
  );
}

interface Props {
  candidate: IngestionPayload["candidates"][number];
  path: string;
  model: TaxReturnInput;
  confirm: (value: W2) => void;
  dismiss: () => void;
}

export function W2Review({ candidate, path, model, confirm, dismiss }: Props) {
  const [draft, setDraft] = useState<Partial<W2>>(candidate.payload);
  const [active, setActive] = useState("box1_wages");
  const wrongYear = candidate.tax_year != null && candidate.tax_year !== model.tax_year;

  function submit() {
    const { id, filer_id, employer_name, employer_ein, box1_wages,
      box2_federal_income_tax_withheld, box3_social_security_wages,
      box4_social_security_tax_withheld, box5_medicare_wages, box6_medicare_tax_withheld } = draft;
    if (wrongYear || !id || !filer_id || !employer_name?.trim() || !employer_ein ||
      box1_wages == null || box2_federal_income_tax_withheld == null ||
      box3_social_security_wages == null || box4_social_security_tax_withheld == null ||
      box5_medicare_wages == null || box6_medicare_tax_withheld == null) return;

    // Apply optional defaults only after the user has reviewed the draft.
    confirm({
      id, filer_id, employer_name: employer_name.trim(), employer_ein, box1_wages,
      box2_federal_income_tax_withheld, box3_social_security_wages,
      box4_social_security_tax_withheld, box5_medicare_wages, box6_medicare_tax_withheld,
      box10_dependent_care_benefits: draft.box10_dependent_care_benefits ?? 0,
      box12_codes: [], box12_items: draft.box12_items ?? [], box14_items: draft.box14_items ?? [],
      box13_statutory_employee: draft.box13_statutory_employee ?? false,
      box13_retirement_plan: draft.box13_retirement_plan ?? false,
      box13_third_party_sick_pay: draft.box13_third_party_sick_pay ?? false,
      state_rows: draft.state_rows ?? [],
    });
  }

  return (
    <article className="w2-review">
      <h3>Review W-2 · {candidate.tax_year ?? "Unknown year"}
        {candidate.tax_year != null && (
          <button type="button" className="help-toggle" onClick={() => setActive("tax_year")}>
            Show year on PDF
          </button>
        )}
      </h3>
      {candidate.warnings.map((warning) => <div key={warning} className="alert warning">{warning}</div>)}
      {wrongYear && <div className="alert error">
        This W-2 is for {candidate.tax_year}. Open a return for that year to import it.
      </div>}
      <div className="w2-split">
        <SourcePage path={path} field={candidate.review[active]} />
        <form onSubmit={(e) => { e.preventDefault(); submit(); }} autoComplete="off">
          {candidate.tax_year == null && (
            <label className="checkbox-row" onFocus={() => setActive("tax_year")}>
              <input type="checkbox" required /> I verified this W-2 is for {model.tax_year}.
            </label>
          )}
          {model.spouse && (
            <label className="field">Employee
              <select value={draft.filer_id} onChange={(e) => setDraft({ ...draft, filer_id: e.target.value })}>
                {[model.primary_filer, model.spouse].map((f, i) => (
                  <option key={f.id} value={f.id}>{i ? "Spouse" : "Primary"} · {f.first_name} {f.last_name}</option>
                ))}
              </select>
            </label>
          )}
          <p>Check each entry against the PDF. Enter 0 for any blank Box 1–6.</p>
          <W2Fields value={draft} change={(patch) => setDraft({ ...draft, ...patch })}
            review={candidate.review} select={setActive} />
          <div className="btn-row">
            <button type="submit" className="btn primary" disabled={wrongYear}>Confirm &amp; Add to Return</button>
            <button type="button" className="btn" onClick={dismiss}>Discard draft</button>
          </div>
        </form>
      </div>
    </article>
  );
}
