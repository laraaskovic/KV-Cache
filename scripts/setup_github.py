#!/usr/bin/env python3
"""Create the kv-compress backlog on GitHub and put it on your Project board.

Creates labels, milestones (with due dates), one epic issue per milestone, the
story issues, links each story to its epic as a sub-issue, adds every issue to
the Project and fills in the Project's number field "Estimate" (hours).
Epics get the sum of their stories.

Safe to re-run: anything that already exists (matched by name or title) is reused.

    gh auth refresh -s project            # once: lets gh edit Projects
    python3 scripts/setup_github.py --dry-run
    python3 scripts/setup_github.py
"""
import argparse
import json
import subprocess
import sys
import time

from backlog import EPICS, LABELS, MILESTONES, epic_hours

DRY = False


def gh(args, payload=None, ok_fail=False):
    cmd = ["gh", "api", *args]
    if payload is not None:
        cmd += ["--input", "-"]
    r = subprocess.run(cmd, input=json.dumps(payload) if payload is not None else None,
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        if ok_fail:
            return None
        sys.exit(f"gh api {' '.join(args)} failed:\n{r.stderr}{r.stdout}")
    return json.loads(r.stdout) if r.stdout.strip() else None


def graphql(query, **variables):
    out = gh(["graphql"], {"query": query, "variables": variables})
    if out.get("errors"):
        sys.exit(f"GraphQL error: {out['errors']}")
    return out["data"]


def paged(path):
    items, page = [], 1
    while True:
        sep = "&" if "?" in path else "?"
        batch = gh([f"{path}{sep}per_page=100&page={page}"])
        items += batch
        if len(batch) < 100:
            return items
        page += 1


def write(desc, fn):
    print(("[dry-run] " if DRY else "") + desc)
    if DRY:
        return None
    out = fn()
    time.sleep(0.7)  # stay under GitHub's content-creation rate limit
    return out


def main():
    global DRY
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default="laraaskovic/KV-Cache")
    ap.add_argument("--owner", default="laraaskovic", help="user that owns the Project")
    ap.add_argument("--project", type=int, default=3, help="Project number from its URL")
    ap.add_argument("--field", default="Estimate", help="number field for estimates")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    DRY = a.dry_run
    repo = a.repo

    # ---- labels
    have = {l["name"] for l in paged(f"repos/{repo}/labels")}
    for name, (color, desc) in LABELS.items():
        if name not in have:
            write(f"label  {name}", lambda: gh(["-X", "POST", f"repos/{repo}/labels"],
                                               {"name": name, "color": color, "description": desc}))

    # ---- milestones
    ms = {m["title"]: m["number"] for m in paged(f"repos/{repo}/milestones?state=all")}
    for title, desc, due in MILESTONES:
        if title not in ms:
            m = write(f"milestone  {title} (due {due})", lambda: gh(
                ["-X", "POST", f"repos/{repo}/milestones"],
                {"title": title, "description": desc, "due_on": f"{due}T23:59:59Z"}))
            ms[title] = m["number"] if m else 0

    # ---- issues
    existing = {i["title"]: i for i in paged(f"repos/{repo}/issues?state=all")
                if "pull_request" not in i}

    def issue(title, body, labels, milestone):
        if title in existing:
            return existing[title]
        i = write(f"issue  {title}", lambda: gh(["-X", "POST", f"repos/{repo}/issues"], {
            "title": title, "body": body, "labels": labels, "milestone": ms[milestone]}))
        i = i or {"number": 0, "id": 0, "node_id": None, "title": title}
        existing[title] = i
        return i

    todo = []  # (issue, hours)
    for e in EPICS:
        epic = issue(e["title"], e["body"], ["epic", *e["labels"]], e["milestone"])
        todo.append((epic, epic_hours(e)))
        linked = set()
        if epic["number"]:
            subs = gh([f"repos/{repo}/issues/{epic['number']}/sub_issues?per_page=100"], ok_fail=True)
            linked = {s["id"] for s in subs or []}
        for title, hours, labels, body in e["stories"]:
            s = issue(title, body, ["story", *labels], e["milestone"])
            todo.append((s, hours))
            if s["id"] not in linked:
                write(f"  sub-issue  #{s['number']} -> #{epic['number']}", lambda: gh(
                    ["-X", "POST", f"repos/{repo}/issues/{epic['number']}/sub_issues"],
                    {"sub_issue_id": s["id"]}, ok_fail=True))

    # ---- project
    proj = graphql("""query($login:String!,$n:Int!){ user(login:$login){ projectV2(number:$n){
        id title fields(first:50){ nodes{ ... on ProjectV2FieldCommon{ id name dataType } } } } } }""",
                   login=a.owner, n=a.project)["user"]["projectV2"]
    print(f"project  #{a.project}: {proj['title']}")
    field = next((f for f in proj["fields"]["nodes"] if f and f["name"] == a.field), None)
    if field and field["dataType"] != "NUMBER":
        sys.exit(f'Field "{a.field}" exists but is {field["dataType"]}, not NUMBER. Use --field.')
    if not field:
        field = write(f"field  {a.field} (number)", lambda: graphql(
            """mutation($p:ID!,$name:String!){ createProjectV2Field(input:{projectId:$p,
               dataType:NUMBER,name:$name}){ projectV2Field{ ... on ProjectV2Field{ id } } } }""",
            p=proj["id"], name=a.field)["createProjectV2Field"]["projectV2Field"])

    for i, hours in todo:
        def add_and_estimate(i=i, hours=hours):
            item = graphql("""mutation($p:ID!,$c:ID!){ addProjectV2ItemById(input:{projectId:$p,
                contentId:$c}){ item{ id } } }""", p=proj["id"], c=i["node_id"])
            graphql("""mutation($p:ID!,$it:ID!,$f:ID!,$v:Float!){ updateProjectV2ItemFieldValue(
                input:{projectId:$p,itemId:$it,fieldId:$f,value:{number:$v}}){ projectV2Item{ id } } }""",
                    p=proj["id"], it=item["addProjectV2ItemById"]["item"]["id"],
                    f=field["id"], v=float(hours))
        write(f"board  #{i['number']} {i['title']}  ->  {a.field} = {hours}", add_and_estimate)

    print("done")


if __name__ == "__main__":
    main()
