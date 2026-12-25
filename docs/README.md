# docs

Documentation for this repo.

- [`spec/`](spec/) — dogfooded behavioral specs and conformance matrices for the workflows, skills, and hooks (`skill-creator` is upstream and carries no local spec by design; see [`spec/README.md`](spec/README.md) for the coverage ledger). Each spec describes *what* and *why* (the contract); its sibling `<spec>.conformance.md` is a section-by-section audit (Conformed / Diverged / Not-built) of the spec against the actual implementation. Statuses live in the spec index (`implemented` for shipped artifacts, `active` for living policy specs).
- [`plans/`](plans/) — implementation plans for specced changes, derived separately from the specs.
- [`progress/`](progress/) — loop/run progress records; dated evidence from each epoch.
