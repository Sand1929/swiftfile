import { useEffect, useState } from "react";
import { swiftfileApi } from "../ipc/client";
import type {
  Dependent,
  FilingStatus,
  ResidencyStatus,
  TaxReturnInput,
} from "../types/swiftfile";
import { DateOfBirthInput } from "./DateOfBirthInput";
import { GuardedInput } from "./GuardedInput";

const isValidTin = (raw: string) => raw.replace(/\D/g, "").length === 9;
const isValidState = (raw: string) => /^[A-Z]{2}$/.test(raw.trim());

interface ProfileScreenProps {
  model: TaxReturnInput;
  onChange: (next: TaxReturnInput) => void;
}

const FILING_STATUS_OPTIONS: { value: FilingStatus; label: string }[] = [
  { value: "single", label: "Single" },
  { value: "married_filing_jointly", label: "Married Filing Jointly" },
  { value: "married_filing_separately", label: "Married Filing Separately" },
  { value: "head_of_household", label: "Head of Household" },
  { value: "qualifying_surviving_spouse", label: "Qualifying Surviving Spouse" },
];

export function ProfileScreen({ model, onChange }: ProfileScreenProps) {
  const [states, setStates] = useState<string[] | null>(null);
  const [loadError, setLoadError] = useState(false);
  useEffect(() => {
    let active = true;
    setStates(null);
    setLoadError(false);
    swiftfileApi.systemInfo().then(({ available_packs }) => {
      if (active) {
        setStates(available_packs
          .filter((p) => p.tax_year === model.tax_year && p.jurisdiction !== "federal")
          .map((p) => p.jurisdiction.toUpperCase()).sort());
      }
    }).catch(() => { if (active) setLoadError(true); });
    return () => { active = false; };
  }, [model.tax_year]);

  const updatePrimary = (patch: Partial<TaxReturnInput["primary_filer"]>) =>
    onChange({ ...model, primary_filer: { ...model.primary_filer, ...patch } });

  const updateAddress = (patch: Partial<NonNullable<TaxReturnInput["address"]>>) => {
    const base = model.address ?? {
      line1: "",
      line2: "",
      city: "",
      state: "CA",
      postal_code: "",
    };
    onChange({ ...model, address: { ...base, ...patch } });
  };

  const handleFilingStatusChange = (status: FilingStatus) => {
    const needsSpouse =
      status === "married_filing_jointly" || status === "married_filing_separately";
    const spouse =
      needsSpouse && !model.spouse
        ? {
            id: "spouse_1",
            first_name: "",
            last_name: model.primary_filer.last_name,
            date_of_birth: "1990-01-01",
            tin: { value: "000-00-0000", type: "ssn" as const },
            is_blind: false,
            can_be_claimed_as_dependent: false,
          }
        : needsSpouse
          ? model.spouse
          : null;
    onChange({ ...model, filing_status: status, spouse });
  };

  const setResidency = (state: string, status: ResidencyStatus | "") => {
    const current = model.state_residencies.find((r) => r.state === state);
    const others = model.state_residencies.filter((r) => r.state !== state);
    onChange({
      ...model,
      state_residencies: status ? [...others, { ...current, state, status }] : others,
    });
  };

  const addDependent = () => {
    const dep: Dependent = {
      id: `dep_${Date.now()}`,
      first_name: "",
      last_name: model.primary_filer.last_name,
      date_of_birth: "2018-01-01",
      relationship: "Child",
      months_lived_with_taxpayer: 12,
      tin: { value: "000-00-0000", type: "ssn" },
      is_student: false,
      is_disabled: false,
    };
    onChange({ ...model, dependents: [...model.dependents, dep] });
  };

  return (
    <div>
      <div className="card">
        <h2>Filing Status &amp; Primary Filer</h2>
        <div className="grid-2">
          <label className="field">
            Filing Status
            <select
              value={model.filing_status ?? "single"}
              onChange={(e) => handleFilingStatusChange(e.target.value as FilingStatus)}
            >
              {FILING_STATUS_OPTIONS.map((opt) => (
                <option key={opt.value} value={opt.value}>
                  {opt.label}
                </option>
              ))}
            </select>
          </label>
          <label className="field">
            Tax Year
            <input type="number" value={model.tax_year} disabled />
          </label>
        </div>

        <div className="grid-3" style={{ marginTop: "0.85rem" }}>
          <label className="field">
            First Name
            <input
              type="text"
              value={model.primary_filer.first_name}
              onChange={(e) => updatePrimary({ first_name: e.target.value })}
            />
          </label>
          <label className="field">
            Middle Initial
            <input
              type="text"
              maxLength={1}
              value={model.primary_filer.middle_initial ?? ""}
              onChange={(e) =>
                updatePrimary({ middle_initial: e.target.value.slice(0, 1) || null })
              }
            />
          </label>
          <label className="field">
            Last Name
            <input
              type="text"
              value={model.primary_filer.last_name}
              onChange={(e) => updatePrimary({ last_name: e.target.value })}
            />
          </label>
          <label className="field">
            SSN / ITIN
            <GuardedInput
              value={model.primary_filer.tin.value}
              isValid={isValidTin}
              hint="Enter 9 digits (e.g., 123-45-6789)"
              placeholder="123-45-6789"
              onValidChange={(val) =>
                updatePrimary({ tin: { ...model.primary_filer.tin, value: val } })
              }
            />
          </label>
          <label className="field">
            Date of Birth
            <DateOfBirthInput
              value={model.primary_filer.date_of_birth}
              onChange={(iso) => updatePrimary({ date_of_birth: iso })}
            />
          </label>
          <label className="field">
            Occupation
            <input
              type="text"
              placeholder="e.g., Software Engineer"
              value={model.primary_filer.occupation ?? ""}
              onChange={(e) => updatePrimary({ occupation: e.target.value || null })}
            />
          </label>
        </div>

        <div className="btn-row" style={{ marginTop: "0.65rem" }}>
          <label className="checkbox-row">
            <input
              type="checkbox"
              checked={model.primary_filer.is_blind}
              onChange={(e) => updatePrimary({ is_blind: e.target.checked })}
            />
            Legally blind
          </label>
          <label className="checkbox-row">
            <input
              type="checkbox"
              checked={model.primary_filer.can_be_claimed_as_dependent}
              onChange={(e) => updatePrimary({ can_be_claimed_as_dependent: e.target.checked })}
            />
            Can be claimed as a dependent on another return
          </label>
        </div>
      </div>

      {model.spouse && (
        <div className="card">
          <h3>Spouse Information</h3>
          <div className="grid-3">
            <label className="field">
              Spouse First Name
              <input
                type="text"
                value={model.spouse.first_name}
                onChange={(e) =>
                  onChange({
                    ...model,
                    spouse: { ...model.spouse!, first_name: e.target.value },
                  })
                }
              />
            </label>
            <label className="field">
              Spouse Last Name
              <input
                type="text"
                value={model.spouse.last_name}
                onChange={(e) =>
                  onChange({
                    ...model,
                    spouse: { ...model.spouse!, last_name: e.target.value },
                  })
                }
              />
            </label>
            <label className="field">
              Spouse SSN / ITIN
              <GuardedInput
                value={model.spouse.tin.value}
                isValid={isValidTin}
                hint="Enter 9 digits (e.g., 987-65-4321)"
                placeholder="987-65-4321"
                onValidChange={(val) =>
                  onChange({
                    ...model,
                    spouse: {
                      ...model.spouse!,
                      tin: { ...model.spouse!.tin, value: val },
                    },
                  })
                }
              />
            </label>
            <label className="field">
              Spouse Date of Birth
              <DateOfBirthInput
                value={model.spouse.date_of_birth}
                onChange={(iso) =>
                  onChange({
                    ...model,
                    spouse: { ...model.spouse!, date_of_birth: iso },
                  })
                }
              />
            </label>
            <label className="field">
              Spouse Occupation
              <input
                type="text"
                placeholder="e.g., Teacher"
                value={model.spouse.occupation ?? ""}
                onChange={(e) =>
                  onChange({
                    ...model,
                    spouse: { ...model.spouse!, occupation: e.target.value || null },
                  })
                }
              />
            </label>
          </div>
        </div>
      )}

      <div className="card">
        <h3>Home Address &amp; State Residency</h3>
        <div className="grid-2">
          <label className="field">
            Street Address
            <input
              type="text"
              value={model.address?.line1 ?? ""}
              onChange={(e) => updateAddress({ line1: e.target.value })}
            />
          </label>
          <label className="field">
            Apt / Unit
            <input
              type="text"
              value={model.address?.line2 ?? ""}
              onChange={(e) => updateAddress({ line2: e.target.value || null })}
            />
          </label>
        </div>
        <div className="grid-3" style={{ marginTop: "0.75rem" }}>
          <label className="field">
            City
            <input
              type="text"
              value={model.address?.city ?? ""}
              onChange={(e) => updateAddress({ city: e.target.value })}
            />
          </label>
          <label className="field">
            State (2-letter)
            <GuardedInput
              value={model.address?.state ?? ""}
              maxLength={2}
              transform={(s) => s.toUpperCase().replace(/[^A-Z]/g, "").slice(0, 2)}
              isValid={isValidState}
              hint="Enter 2-letter state (e.g., CA)"
              onValidChange={(val) => updateAddress({ state: val })}
            />
          </label>
          <label className="field">
            ZIP Code
            <input
              type="text"
              value={model.address?.postal_code ?? ""}
              onChange={(e) => updateAddress({ postal_code: e.target.value })}
            />
          </label>
        </div>

        <div style={{ marginTop: "1rem", paddingTop: "0.85rem", borderTop: "1px solid var(--border)" }}>
          <h3>State returns for {model.tax_year}</h3>
          {loadError && <div className="alert error">Could not load installed state TaxPacks.</div>}
          {states?.length === 0 && <p>No state TaxPacks installed for this year.</p>}
          <div className="grid-3">
            {states?.map((state) => (
              <label key={state} className="field">
                {state} residency
                <select
                  value={model.state_residencies.find((r) => r.state === state)?.status ?? ""}
                  onChange={(e) => setResidency(state, e.target.value as ResidencyStatus | "")}
                >
                  <option value="">Do not include</option>
                  <option value="full_year">Full-year resident</option>
                  <option value="part_year">Part-year resident</option>
                  <option value="nonresident">Nonresident</option>
                </select>
              </label>
            ))}
          </div>
        </div>
      </div>

      <div className="card">
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <h3>Dependents ({model.dependents.length})</h3>
          <button className="btn" type="button" onClick={addDependent}>
            + Add Dependent
          </button>
        </div>
        {model.dependents.map((dep, idx) => (
          <div
            key={dep.id}
            style={{
              borderTop: "1px solid var(--border)",
              paddingTop: "0.75rem",
              marginTop: "0.75rem",
            }}
          >
            <div className="grid-3">
              <label className="field">
                First Name
                <input
                  type="text"
                  value={dep.first_name}
                  onChange={(e) => {
                    const next = [...model.dependents];
                    next[idx] = { ...dep, first_name: e.target.value };
                    onChange({ ...model, dependents: next });
                  }}
                />
              </label>
              <label className="field">
                Last Name
                <input
                  type="text"
                  value={dep.last_name}
                  onChange={(e) => {
                    const next = [...model.dependents];
                    next[idx] = { ...dep, last_name: e.target.value };
                    onChange({ ...model, dependents: next });
                  }}
                />
              </label>
              <label className="field">
                Relationship
                <input
                  type="text"
                  value={dep.relationship}
                  onChange={(e) => {
                    const next = [...model.dependents];
                    next[idx] = { ...dep, relationship: e.target.value };
                    onChange({ ...model, dependents: next });
                  }}
                />
              </label>
              <label className="field">
                SSN
                <GuardedInput
                  value={dep.tin?.value ?? ""}
                  isValid={(s) => s.trim() === "" || isValidTin(s)}
                  hint="Leave blank or enter 9 digits"
                  placeholder="000-00-0000"
                  onValidChange={(val) => {
                    const next = [...model.dependents];
                    next[idx] = {
                      ...dep,
                      tin: val.trim() ? { value: val, type: "ssn" } : null,
                    };
                    onChange({ ...model, dependents: next });
                  }}
                />
              </label>
              <label className="field">
                Date of Birth
                <DateOfBirthInput
                  value={dep.date_of_birth}
                  onChange={(iso) => {
                    const next = [...model.dependents];
                    next[idx] = { ...dep, date_of_birth: iso };
                    onChange({ ...model, dependents: next });
                  }}
                />
              </label>
              <label className="field">
                Months Lived With You
                <input
                  type="number"
                  min={0}
                  max={12}
                  value={dep.months_lived_with_taxpayer}
                  onChange={(e) => {
                    const next = [...model.dependents];
                    next[idx] = { ...dep, months_lived_with_taxpayer: Number(e.target.value) };
                    onChange({ ...model, dependents: next });
                  }}
                />
              </label>
            </div>
            <button
              className="btn danger"
              type="button"
              style={{ marginTop: "0.5rem" }}
              onClick={() =>
                onChange({
                  ...model,
                  dependents: model.dependents.filter((d) => d.id !== dep.id),
                })
              }
            >
              Remove Dependent
            </button>
          </div>
        ))}
      </div>
    </div>
  );
}
