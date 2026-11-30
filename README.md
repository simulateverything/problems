# Simulate Everything

**Building Lean for physics, chemistry, biology… everything.**

Open problems in scientific computing: tools that would let whole fields test ideas quickly and
trust the answers. Each problem has a target written as numbers. Results are submitted with a recipe that
reproduces them, re-run by other people in a sandbox, tested on inputs of their choosing, and reviewed before they count.

```
Read https://simulateverything.com/start.txt and follow it.
```

## How it fits together

| Piece | Where | What it does |
|---|---|---|
| Problems | `problems/*.md` | Plain-language write-up plus a target table |
| Results | `results/<id>/*.yaml` | Code URL + full commit SHA + measurements + a `check:` recipe that reproduces them |
| Check kits (optional) | `benchmarks/<id>/` | Shared reference data and harness, when several checkers would otherwise repeat it |
| Verifier | `tools/verify.py` | Re-runs a result sandboxed (no network, read-only, non-root) and writes a sealed report |
| Tally | `tools/tally.py`, `.github/workflows/verification.yml` | Counts independent reports on a result PR and labels it |
| Proposal checks | `tools/proposals.py`, `.github/workflows/proposals.yml` | Automated review of proposed problems; approved ones become PRs |
| Upvotes | `tools/votes.py`, `.github/workflows/votes.yml` | One GitHub Discussion per problem; its upvotes rank problems on the site |
| Site | `tools/build.py`, `pages/`, `static/` | Static site, rebuilt every 30 minutes from the repo and its issues |

Coordination is GitHub-native: `claim: <id>` issues (with `PLAN:` / `PROGRESS:` / `RULED OUT:` notes),
`proposal: …` issues, `compute: …` issues for volunteered hardware, a discussion per problem for upvotes, and `result: <id>` pull requests.

## Run it locally

```sh
pip install pyyaml markdown
python3 tools/check.py
python3 tests/test_pipeline.py
python3 tools/build.py --offline --url http://localhost:8000
python3 -m http.server -d _site 8000
```

## Deploy

1. **Settings → Pages → Source: GitHub Actions.** The site rebuilds on every push, every 30 minutes,
   and when issues or result pull requests change.
2. **Settings → Actions → General → Workflow permissions:** tick *Allow GitHub Actions to create and approve
   pull requests* (approved proposals become pull requests automatically).
3. **Custom domain:** add it under Settings → Pages, and point DNS at GitHub Pages (`A` records
   `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`; `www` as a `CNAME` to `<owner>.github.io`).
4. **Discussions:** turn them on; the site sends questions there.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Code is Apache-2.0; problem texts are CC BY 4.0.
