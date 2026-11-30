#!/usr/bin/env python3
"""One GitHub Discussion per problem, used for upvotes and conversation.

  python3 tools/votes.py sync        # create a discussion for every problem that doesn't have one
  python3 tools/votes.py list        # print current upvote counts

Discussions are matched to problems by a hidden marker in their body, so titles can be edited
and discussions can be moved between categories freely. The category for new discussions is
`vote_category` in site.yml (falls back to "Ideas" if that category doesn't exist). Only problems
reviewed by a specialist get one up front; for the rest, the first person to upvote creates it from
a prefilled form (`vote_category_slug` in site.yml), and the build picks it up by its marker.
Runs in GitHub Actions on every push to main (.github/workflows/votes.yml).
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402
import svlib  # noqa: E402

QUERY = """query($owner:String!,$name:String!,$after:String){repository(owner:$owner,name:$name){
  id discussionCategories(first:50){nodes{id name}}
  discussions(first:100,after:$after){pageInfo{hasNextPage endCursor}
    nodes{id number title url upvoteCount body comments{totalCount} category{name}}}}}"""


def graphql(query: str, **variables) -> dict:
    args = ["gh", "api", "graphql", "-f", f"query={query}"]
    for k, v in variables.items():
        if v is not None:
            args += ["-f", f"{k}={v}"]
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stderr.strip())
    data = json.loads(r.stdout)
    if data.get("errors"):
        raise RuntimeError(json.dumps(data["errors"]))
    return data["data"]


def fetch(repo: str):
    owner, name = repo.split("/")
    after, found, repo_id, cats = None, {}, None, {}
    while True:
        d = graphql(QUERY, owner=owner, name=name, after=after)["repository"]
        repo_id = d["id"]
        cats = {c["name"]: c["id"] for c in d["discussionCategories"]["nodes"]}
        for n in d["discussions"]["nodes"]:
            m = svlib.VOTE_MARKER_RE.search(n.get("body") or "")
            if m and m.group(1) not in found:
                found[m.group(1)] = n
        if not d["discussions"]["pageInfo"]["hasNextPage"]:
            return repo_id, cats, found
        after = d["discussions"]["pageInfo"]["endCursor"]


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "list"
    cfg = yaml.safe_load((build.ROOT / "site.yml").read_text())
    repo = os.environ.get("GITHUB_REPOSITORY") or cfg["repo"]
    site = cfg["url"].rstrip("/")
    fields = {f["id"]: f for f in build.load_yaml(build.ROOT / "fields.yml")}
    problems = build.load_problems(fields)
    repo_id, cats, found = fetch(repo)
    if cmd == "list":
        for p in problems:
            n = found.get(p["id"])
            print(f"{(n or {}).get('upvoteCount', '-'):>5}  {p['id']}  {(n or {}).get('url', '(no discussion yet)')}")
        return
    if cmd != "sync":
        raise SystemExit(__doc__)
    want = cfg.get("vote_category", "Problems")
    cat = cats.get(want) or cats.get("Ideas") or next(iter(cats.values()))
    created = 0
    for p in problems:
        # Reviewed problems get a discussion up front. For the rest, the site's Upvote button opens a
        # prefilled "new discussion" form, so the first voter creates it (and nothing is spammed).
        if p["id"] in found or p["status"] == "solved" or not p["reviewed"]:
            continue
        body = (f"**{p['short']}**\n\n"
                f"Want to see this solved? **Upvote this discussion** (the ▲ arrow). The most upvoted open problems "
                f"are shown first on [{site.split('://')[-1]}]({site}/).\n\n"
                f"Questions, ideas, related work and offers of help are welcome in the comments.\n\n"
                f"→ Full problem: {site}/p/{p['id']}/\n\n{svlib.vote_marker(p['id'])}")
        mutation = ("mutation($repo:ID!,$cat:ID!,$title:String!,$body:String!){createDiscussion(input:"
                    "{repositoryId:$repo,categoryId:$cat,title:$title,body:$body}){discussion{url}}}")
        d = graphql(mutation, repo=repo_id, cat=cat, title=p["title"], body=body)
        print("created", d["createDiscussion"]["discussion"]["url"])
        created += 1
    print(f"votes: {created} created, {len(found)} already existed")


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, build.DataError) as e:
        print(f"votes: {e}", file=sys.stderr)
        sys.exit(1)
