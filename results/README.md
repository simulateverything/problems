# Results

One YAML file per result, at `results/<problem-id>/<handle>-<yyyymmdd>.yaml`.
Start from [`_template.yaml`](./_template.yaml). Check it with `python3 tools/check.py`.

A result is credited when its `status` is `reproduced` or `verified`. Maintainers set
that, and append to `reproductions`, after someone other than the author reruns it
and posts `/reproduced` with their numbers on the pull request.
