# Judges

A judge turns a problem's target table into a command that prints numbers.
Each lives in `judges/<problem-id>/`:

| File | What it holds |
|---|---|
| `judge.yml` | `status` (draft \| ready), `version`, `built_by` (handles), `hardware`, and how each target line is measured |
| `README.md` | What is measured, how, and why, in plain words |
| `DATA.md` | Where every reference number comes from: program, version, inputs, licence, checksums |
| `run.py` | The harness: runs a submission's command, prints one JSON object of metrics |

Large data goes in a public archive (Zenodo, Hugging Face) with checksums, not in git.
Blind data stays out of the repository, or is generated fresh after a submission's code is frozen.

When a judge is merged with `status: ready`, the problem page switches to "Judge ready"
and the builders share 30% of the problem's points.

Example `judge.yml`:

```yaml
status: draft
version: v0
built_by: [your-handle]
hardware: 1x NVIDIA H100 80GB
measures:
  - target: Relative conformer and reaction energies vs CCSD(T)/CBS
    how: MAE over 1,200 blind conformer pairs, kcal/mol
```
