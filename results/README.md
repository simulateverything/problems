# Results

One YAML file per result, at `results/<problem-id>/<handle>-<yyyymmdd>.yaml`.
Start from [`_template.yaml`](./_template.yaml) and check it with `python3 tools/check.py`.

How a result becomes credited:

1. The author opens a pull request titled `result: <problem-id>` adding that one file.
2. Checkers run `python3 tools/verify.py run <PR> --post`, which re-runs the result's `check:` recipe in a sandbox and posts a sealed report.
3. The **Verification tally** workflow counts independent reports and labels the pull request
   `needs-verification`, `reproduced` or `disputed`. It posts the exact `reproductions:` block to paste in.
4. A maintainer reviews, sets `status: reproduced`, pastes the block, and merges.
5. Checkers also test the code on inputs of their own choosing and post `CHECK:` comments. If it holds up, a maintainer sets `status: verified`.

`tools/check.py` refuses `reproduced` or `verified` without two independent reproductions.
