"""End-to-end return evaluation orchestrating Federal -> State TaxPacks and validation."""

from __future__ import annotations

from dataclasses import dataclass

from swiftfile.compiler import compile_ca_inputs, compile_federal_inputs
from swiftfile.engine import JurisdictionEvaluationResult, TaxPackEvaluator
from swiftfile.model.taxpayer import TaxReturnInput
from swiftfile.taxpack import LoadedTaxPack, TaxPackRepository
from swiftfile.validation import Diagnostic, validate_return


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
    """Compile documents, evaluate Federal then State TaxPacks, and run pre-filing diagnostics."""
    prefs = preferred_returns or {}

    # 1. Federal always evaluates first
    fed_pack = repository.load("federal", model.tax_year)
    fed_inputs = compile_federal_inputs(model)
    fed_eval = TaxPackEvaluator(fed_pack)
    fed_result = fed_eval.evaluate(
        facts=fed_inputs.facts,
        choices=fed_inputs.choices,
        elections=fed_inputs.elections,
        row_inputs=fed_inputs.row_inputs,
        contributions=fed_inputs.contributions,
        preferred_return_form_id=prefs.get("federal"),
    )

    packs: dict[str, LoadedTaxPack] = {"federal": fed_pack}
    states: dict[str, JurisdictionEvaluationResult] = {}

    # 2. Evaluate requested states (currently CA bridge; future states plug in here)
    target_states = sorted({r.state.lower() for r in model.state_residencies})
    for state_code in target_states:
        if state_code == "ca":
            ca_pack = repository.load("ca", model.tax_year)
            ca_inputs = compile_ca_inputs(model, fed_result)
            ca_eval = TaxPackEvaluator(ca_pack)
            states["ca"] = ca_eval.evaluate(
                facts=ca_inputs.facts,
                choices=ca_inputs.choices,
                elections=ca_inputs.elections,
                row_inputs=ca_inputs.row_inputs,
                contributions=ca_inputs.contributions,
                preferred_return_form_id=prefs.get("ca"),
            )
            packs["ca"] = ca_pack

    diagnostics = validate_return(model, fed_result, states)
    return ReturnEvaluationResult(
        tax_year=model.tax_year,
        federal=fed_result,
        states=states,
        diagnostics=diagnostics,
        packs=packs,
    )
