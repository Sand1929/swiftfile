# State Rules

State rules are stored by state abbreviation and tax year:

```text
rules/states/<state>/ty<year>/
```

For example:

```text
rules/states/ca/ty2025/
rules/states/ny/ty2025/
```

Each state tax-year module should expose a state-level derivation function that consumes `TaxReturnInput` and an existing `FactStore` containing federal facts.
