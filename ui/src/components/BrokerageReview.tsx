import { useEffect, useMemo, useRef, useState } from "react";
import {
  filterReviewItems,
  formatCents,
  reasonLabel,
  rowLabelText,
  summarizeReviewItems,
} from "../brokerageReview";
import { swiftfileApi } from "../ipc/client";
import type { Form1099B, IngestionPayload, ReviewDispositionItem } from "../types/swiftfile";

const PAGE_SIZE = 50;

interface ActiveSource {
  page: number;
  bbox: [number, number, number, number] | null;
  label: string;
}

function BrokeragePdfPreview({ path, source }: { path: string; source: ActiveSource }) {
  const [zoom, setZoom] = useState(false);
  const [image, setImage] = useState("");
  const [error, setError] = useState(false);
  const viewport = useRef<HTMLDivElement>(null);
  const { page, bbox } = source;

  useEffect(() => {
    let cancelled = false;
    setImage("");
    setError(false);
    swiftfileApi.previewImportPage(path, page).then(
      (png) => {
        if (!cancelled) setImage(`data:image/png;base64,${png}`);
      },
      () => {
        if (!cancelled) setError(true);
      },
    );
    return () => {
      cancelled = true;
    };
  }, [path, page]);

  function center() {
    const el = viewport.current;
    if (!el || !bbox) return;
    el.scrollLeft = ((bbox[0] + bbox[2]) / 2) * el.scrollWidth - el.clientWidth / 2;
    el.scrollTop = ((bbox[1] + bbox[3]) / 2) * el.scrollHeight - el.clientHeight / 2;
  }

  useEffect(center, [bbox, zoom]);

  return (
    <aside className="w2-preview">
      <div className="btn-row">
        <strong>Page {page}</strong>
        <span className="brokerage-source-label">{source.label}</span>
        <button type="button" className="btn" onClick={() => setZoom(!zoom)}>
          {zoom ? "Fit" : "Zoom in"}
        </button>
      </div>
      <div ref={viewport} className="w2-viewport">
        {error ? (
          <p className="alert warning">Preview unavailable. Check the original PDF.</p>
        ) : image ? (
          <div style={{ position: "relative", width: zoom ? "220%" : "100%" }}>
            <img onLoad={center} src={image} alt={`Original brokerage statement, page ${page}`} />
            {bbox && (
              <div
                className="w2-highlight"
                style={{
                  left: `${bbox[0] * 100}%`,
                  top: `${bbox[1] * 100}%`,
                  width: `${(bbox[2] - bbox[0]) * 100}%`,
                  height: `${(bbox[3] - bbox[1]) * 100}%`,
                }}
              />
            )}
          </div>
        ) : (
          <p>Loading preview…</p>
        )}
      </div>
      <small>Select any row to highlight its source line on the original statement.</small>
    </aside>
  );
}

interface Props {
  candidate: IngestionPayload["candidates"][number];
  path: string;
  fileKind: string;
  confirm: (value: Form1099B) => void;
  dismiss: () => void;
}

export function BrokerageReview({ candidate, path, fileKind, confirm, dismiss }: Props) {
  const payload = candidate.payload as unknown as Form1099B;
  const editableLots = payload.lots ?? [];
  const reviewItems: ReviewDispositionItem[] = candidate.review_items ?? [];
  const summary = useMemo(() => summarizeReviewItems(reviewItems), [reviewItems]);

  const [tab, setTab] = useState<"editable" | "review">(
    editableLots.length > 0 ? "editable" : "review",
  );
  const [query, setQuery] = useState("");
  const [reasonFilter, setReasonFilter] = useState("");
  const [pageIdx, setPageIdx] = useState(0);

  const initialSource = useMemo<ActiveSource | null>(() => {
    if (fileKind !== "pdf") return null;
    const firstLot = candidate.review["lots.0"]?.sources[0];
    if (firstLot) {
      return { page: firstLot.page, bbox: firstLot.bbox, label: "Editable lot #1" };
    }
    const firstReview = reviewItems[0]?.source;
    if (firstReview) {
      return {
        page: firstReview.page,
        bbox: firstReview.bbox,
        label: reviewItems[0].description,
      };
    }
    return null;
  }, [candidate.review, fileKind, reviewItems]);

  const [activeSource, setActiveSource] = useState<ActiveSource | null>(initialSource);
  const [selectedKey, setSelectedKey] = useState<string>(
    editableLots.length > 0 ? "lots.0" : reviewItems[0]?.row_id ?? "",
  );

  const filteredReview = useMemo(
    () => filterReviewItems(reviewItems, query, reasonFilter),
    [reviewItems, query, reasonFilter],
  );
  const totalPages = Math.max(1, Math.ceil(filteredReview.length / PAGE_SIZE));
  const clampedPage = Math.min(pageIdx, totalPages - 1);
  const visibleReview = filteredReview.slice(
    clampedPage * PAGE_SIZE,
    (clampedPage + 1) * PAGE_SIZE,
  );

  const canPreviewPdf = fileKind === "pdf" && activeSource !== null;

  return (
    <article className="w2-review brokerage-review">
      <div className="brokerage-header">
        <div>
          <h3>
            Review 1099-B · {payload.broker_name || "Imported Broker"}
            {candidate.tax_year != null ? ` · ${candidate.tax_year}` : ""}
          </h3>
          <div className="brokerage-badges">
            <span className="topic-pill required">{editableLots.length} editable lot(s)</span>
            {reviewItems.length > 0 && (
              <span className="brokerage-pill warn">
                {reviewItems.length} read-only review row(s)
              </span>
            )}
            {summary.options > 0 && (
              <span className="brokerage-pill">{summary.options} option(s)</span>
            )}
            {summary.unknownBasis > 0 && (
              <span className="brokerage-pill warn">
                {summary.unknownBasis} unknown basis
              </span>
            )}
            {summary.digitalAssets > 0 && (
              <span className="brokerage-pill">{summary.digitalAssets} 1099-DA</span>
            )}
          </div>
        </div>
        <div className="btn-row">
          <button
            type="button"
            className="btn primary"
            disabled={editableLots.length === 0}
            onClick={() => confirm(payload)}
          >
            {editableLots.length > 0
              ? `Confirm & Add ${editableLots.length} Editable Lot(s)`
              : "No Auto-Filing Lots"}
          </button>
          <button type="button" className="btn" onClick={dismiss}>
            Dismiss
          </button>
        </div>
      </div>

      {candidate.warnings.map((warning) => (
        <div key={warning} className="alert warning">
          {warning}
        </div>
      ))}

      <div className="btn-row brokerage-tabs">
        <button
          type="button"
          className={`pill-btn ${tab === "editable" ? "selected" : ""}`}
          onClick={() => setTab("editable")}
        >
          Editable lots ({editableLots.length})
        </button>
        <button
          type="button"
          className={`pill-btn ${tab === "review" ? "selected" : ""}`}
          onClick={() => setTab("review")}
        >
          Read-only review ({reviewItems.length})
        </button>
      </div>

      <div className={canPreviewPdf ? "w2-split" : undefined}>
        {canPreviewPdf && activeSource && (
          <BrokeragePdfPreview path={path} source={activeSource} />
        )}

        <div className="brokerage-table-panel">
          {tab === "editable" ? (
            editableLots.length === 0 ? (
              <div className="alert info">
                No transactions on this statement qualified for automatic filing. Inspect the{" "}
                <strong>Read-only review</strong> tab to verify option, noncovered, unknown-basis,
                or digital asset entries.
              </div>
            ) : (
              <div className="brokerage-table-wrap">
                <table className="data-table">
                  <thead>
                    <tr>
                      <th>Security</th>
                      <th>Sold / Acq</th>
                      <th>Proceeds</th>
                      <th>Basis</th>
                      <th>Wash</th>
                      <th>Term</th>
                    </tr>
                  </thead>
                  <tbody>
                    {editableLots.map((lot, i) => {
                      const key = `lots.${i}`;
                      const src = candidate.review[key]?.sources[0];
                      return (
                        <tr
                          key={key}
                          className={`brokerage-row ${selectedKey === key ? "selected" : ""}`}
                          onClick={() => {
                            setSelectedKey(key);
                            if (src) {
                              setActiveSource({
                                page: src.page,
                                bbox: src.bbox,
                                label: lot.description,
                              });
                            }
                          }}
                        >
                          <td>
                            <div className="brokerage-desc">{lot.description}</div>
                            {src && <small className="brokerage-meta">p. {src.page}</small>}
                          </td>
                          <td className="mono brokerage-dates">
                            <div>{lot.date_sold}</div>
                            <small className="brokerage-meta">{lot.date_acquired ?? "Various"}</small>
                          </td>
                          <td className="mono">{formatCents(lot.proceeds)}</td>
                          <td className="mono">{formatCents(lot.cost_basis)}</td>
                          <td className="mono">
                            {lot.adjustment_amount ? formatCents(lot.adjustment_amount) : "—"}
                          </td>
                          <td>{lot.term === "short" ? "Short" : "Long"}</td>
                        </tr>
                      );
                    })}
                  </tbody>
                </table>
              </div>
            )
          ) : reviewItems.length === 0 ? (
            <div className="alert success">
              All extracted transactions qualified as editable lots; no rows were held for manual
              review.
            </div>
          ) : (
            <div>
              <div className="alert info">
                <strong>Read-only · excluded from automatic filing.</strong> Options, unknown cost
                basis, noncovered lots, digital assets, and unreconciled rows stay here for manual
                verification.
              </div>

              <div className="btn-row brokerage-filters">
                <input
                  type="text"
                  placeholder="Filter by description, date, box, or page…"
                  value={query}
                  onChange={(e) => {
                    setQuery(e.target.value);
                    setPageIdx(0);
                  }}
                />
                <select
                  aria-label="Filter by review reason"
                  value={reasonFilter}
                  onChange={(e) => {
                    setReasonFilter(e.target.value);
                    setPageIdx(0);
                  }}
                >
                  <option value="">All reasons ({reviewItems.length})</option>
                  {summary.reasons.map((r) => (
                    <option key={r.code} value={r.code}>
                      {reasonLabel(r.code)} ({r.count})
                    </option>
                  ))}
                </select>
              </div>

              <div className="brokerage-table-wrap">
                <table className="data-table">
                  <thead>
                    <tr>
                      <th>Security / Type</th>
                      <th>Sold / Acq</th>
                      <th>Proceeds</th>
                      <th>Basis</th>
                      <th>Wash</th>
                      <th>Review Reasons</th>
                    </tr>
                  </thead>
                  <tbody>
                    {visibleReview.map((item) => {
                      const basisUnknown = item.basis_is_unknown || item.cost_basis == null;
                      return (
                        <tr
                          key={item.row_id}
                          className={`brokerage-row ${selectedKey === item.row_id ? "selected" : ""}`}
                          onClick={() => {
                            setSelectedKey(item.row_id);
                            setActiveSource({
                              page: item.source.page,
                              bbox: item.source.bbox,
                              label: item.description,
                            });
                          }}
                        >
                          <td>
                            <div className="brokerage-desc">{item.description}</div>
                            <small className="brokerage-meta">
                              {rowLabelText(item.row_label)} · {item.form_type}
                              {item.form8949_box ? ` · Box ${item.form8949_box}` : ""} · p.{" "}
                              {item.source.page}
                            </small>
                          </td>
                          <td className="mono brokerage-dates">
                            <div>{item.date_sold ?? "—"}</div>
                            <small className="brokerage-meta">
                              {item.date_acquired ?? "Various / —"}
                            </small>
                          </td>
                          <td className="mono">{formatCents(item.proceeds)}</td>
                          <td className={basisUnknown ? "brokerage-unknown" : "mono"}>
                            {basisUnknown ? "Unknown" : formatCents(item.cost_basis)}
                          </td>
                          <td className="mono">
                            {item.wash_sale ? formatCents(item.wash_sale) : "—"}
                          </td>
                          <td>
                            <div className="brokerage-reasons">
                              {item.review_reasons.map((code) => (
                                <span key={code} className="brokerage-reason-tag">
                                  {reasonLabel(code)}
                                </span>
                              ))}
                            </div>
                          </td>
                        </tr>
                      );
                    })}
                  </tbody>
                </table>
              </div>

              {totalPages > 1 && (
                <div className="btn-row brokerage-pager">
                  <button
                    type="button"
                    className="btn"
                    disabled={clampedPage === 0}
                    onClick={() => setPageIdx((p) => Math.max(0, p - 1))}
                  >
                    Previous
                  </button>
                  <small>
                    Showing {clampedPage * PAGE_SIZE + 1}–
                    {Math.min((clampedPage + 1) * PAGE_SIZE, filteredReview.length)} of{" "}
                    {filteredReview.length}
                  </small>
                  <button
                    type="button"
                    className="btn"
                    disabled={clampedPage + 1 >= totalPages}
                    onClick={() => setPageIdx((p) => Math.min(totalPages - 1, p + 1))}
                  >
                    Next
                  </button>
                </div>
              )}
            </div>
          )}
        </div>
      </div>
    </article>
  );
}
