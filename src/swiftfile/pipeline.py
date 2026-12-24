"""End-to-end return evaluation orchestrating Federal -> State TaxPacks and validation."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from swiftfile.engine import JurisdictionEvaluationResult, TaxPackEvaluator, run_taxpack_intake
from swiftfile.model.taxpayer import TaxReturnInput
from swiftfile.taxpack import LoadedTaxPack, TaxPackRepository
from swiftfile.validation import Diagnostic, validate_return

# Cache compiled TaxPackEvaluators by (pack_root, pack_version) so 79+ AST rule
# modules are validated and compiled once instead of on every keystroke/evaluation.
_EVALUATOR_CACHE: dict[tuple[Path, str], TaxPackEvaluator] = {}


def get_cached_evaluator(pack: LoadedTaxPack) -> TaxPackEvaluator:
    """Return a cached compiled TaxPackEvaluator for `pack`."""
    key = (pack.root_dir, pack.manifest.pack_version)
    evaluator = _EVALUATOR_CACHE.get(key)
    if evaluator is None or evaluator.taxpack is not pack:
        evaluator = TaxPackEvaluator(pack)
        _EVALUATOR_CACHE[key] = evaluator
    return evaluator


@dataclass(frozen=True)
class ReturnEvaluationResult:
    tax_year: int
    federal: JurisdictionEvaluationResult
    states: dict[str, JurisdictionEvaluationResult]
    diagnostics: tuple[Diagnostic, ...]
    packs: dict[str, LoadedTaxPack]

    @property
    def has_blocking_errors(self) -> bool:
        return any(diag.severity.value == "error" for diag in self.diagnostics)


def evaluate_return(
    model: TaxReturnInput,
    repository: TaxPackRepository,
    *,
    preferred_returns: dict[str, str] | None = None,
) -> ReturnEvaluationResult:
    """Execute Federal then any installed State TaxPacks (using each TaxPack's `intake-bindings.json`)."""
    prefs = preferred_returns or {}

    # 1. Federal always evaluates first
    fed_pack = repository.load("federal", model.tax_year)
    fed_inputs = run_taxpack_intake(fed_pack, model)
    fed_eval = get_cached_evaluator(fed_pack)
    fed_extra = [fid for fid in model.enabled_schedules if fid.startswith("federal.")]
    fed_result = fed_eval.evaluate(
        facts=fed_inputs.facts,
        choices=fed_inputs.choices,
        elections=fed_inputs.elections,
        row_inputs=fed_inputs.row_inputs,
        contributions=fed_inputs.contributions,
        handled_input_ids=fed_inputs.handled_input_ids,
        preferred_return_form_id=prefs.get("federal"),
        extra_active_schedules=fed_extra,
    )

    packs: dict[str, LoadedTaxPack] = {"federal": fed_pack}
    states: dict[str, JurisdictionEvaluationResult] = {}

    # 2. Evaluate any requested state whose TaxPack is installed — zero state tax law in swiftfile!
    available_set = set(repository.available_packs())
    target_states = sorted({r.state.lower() for r in model.state_residencies})
    for state_code in target_states:
        if (state_code, model.tax_year) not in available_set:
            continue
        state_pack = repository.load(state_code, model.tax_year)
        state_inputs = run_taxpack_intake(state_pack, model, fed_result)
        state_eval = get_cached_evaluator(state_pack)
        state_extra = [fid for fid in model.enabled_schedules if fid.startswith(f"{state_code}.")]
        states[state_code] = state_eval.evaluate(
            facts=state_inputs.facts,
            choices=state_inputs.choices,
            elections=state_inputs.elections,
            row_inputs=state_inputs.row_inputs,
            contributions=state_inputs.contributions,
            handled_input_ids=state_inputs.handled_input_ids,
            preferred_return_form_id=prefs.get(state_code),
            extra_active_schedules=state_extra,
        )
        packs[state_code] = state_pack

    diagnostics = validate_return(model, fed_result, states)
    return ReturnEvaluationResult(
        tax_year=model.tax_year,
        federal=fed_result,
        states=states,
        diagnostics=diagnostics,
        packs=packs,
    )
