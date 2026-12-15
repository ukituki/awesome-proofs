"""Check the Awesome Proofs dataset and regenerate the GitHub directory."""
import argparse
import datetime
import json
import re
from pathlib import Path
from urllib.parse import urlsplit
from pages import build

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://ukituki.github.io/awesome-proofs/"
GROUPS = {
    "Law & policy": ("Law", "Tax & trade"),
    "Natural sciences": ("Physics", "Chemistry", "Life sciences", "Earth science"),
    "Economics & finance": ("Economics", "Finance"),
    "Computing": ("Algorithms", "Hardware", "Software"),
    "AI & statistics": ("AI", "Statistics"),
    "Mathematics": ("Mathematics",),
    "Society & culture": ("Society", "Humanities", "Philosophy"),
}
KINDS = {"Formal theory", "Data audit", "Rule engine", "Verified software",
         "Reference library", "Teaching", "Benchmark"}
LINK_KINDS = {"site", "post", "paper", "video", "docs"}
REQUIRED = "repo name group domain kind summary scope source reviewed question slug prompt".split()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate(rows, collections):
    repos, names, titles = set(), set(), set()
    for i, row in enumerate(rows):
        for key in REQUIRED:
            require(isinstance(row.get(key), str) and row[key].strip()
                    and '\n' not in row[key], f"Record {i} has invalid {key}")
        repo = row["repo"]
        require(re.fullmatch(r"[a-zA-Z0-9-]+/[a-zA-Z0-9_.-]+", repo), repo)
        require(repo.lower() not in repos, f"Duplicate repo {repo}")
        require(row["name"] not in names, f"Duplicate name {row['name']}")
        repos.add(repo.lower())
        names.add(row["name"])
        require(row["domain"] in GROUPS.get(row["group"], ()), f"Invalid subject in {repo}")
        require(row["kind"] in KINDS, f"Invalid type in {repo}")
        tags = row.get("tags")
        require(isinstance(tags, list) and tags and all(isinstance(t, str) and t.strip()
                for t in tags), f"Invalid tags in {repo}")
        datetime.date.fromisoformat(row["reviewed"])
        for key in ("license", "toolchain"):
            require(key in row and key + "_url" in row and
                    bool(row[key]) == bool(row[key + "_url"]), f"Incomplete {key} in {repo}")
        links = row.get("links", [])
        require(isinstance(links, list), f"links must be a list in {repo}")
        seen_links = set()
        for link in links:
            require(isinstance(link, dict) and set(link) == {"label", "url", "kind"},
                    f"Each link needs exactly label, url and kind in {repo}")
            require(isinstance(link["label"], str) and link["label"].strip()
                    and '\n' not in link["label"], f"Invalid link label in {repo}")
            require(link["kind"] in LINK_KINDS, f"Unknown link kind {link['kind']} in {repo}")
            url = urlsplit(link["url"] if isinstance(link["url"], str) else "")
            require(url.scheme == "https" and url.netloc, f"Link must be an https URL in {repo}")
            require(link["url"] not in seen_links, f"Duplicate link {link['url']} in {repo}")
            seen_links.add(link["url"])
        for key in ("source", "license_url", "toolchain_url"):
            if row[key] is None:
                continue
            url = urlsplit(row[key])
            require(url.scheme == "https" and url.netloc == "github.com" and
                    '/'.join(url.path.strip('/').split('/')[:2]).lower() == repo.lower(),
                    f"Check {key} in {repo}")
    for c in collections:
        title = c["title"]
        require(title and title not in titles and c["description"], f"Check {title}")
        titles.add(title)
        members = c["projects"]
        require(members and len(members) == len(set(members)), f"Duplicate in {title}")
        require(set(members) <= names, f"Unknown project in {title}: {set(members)-names}")


def md(value):
    return re.sub(r'([\\*\[\]<>\x60])', r'\\\1', value)


def generate(rows, collections):
    subjects = {row["domain"] for row in rows}
    lines = [
        "# Awesome Proofs",
        "",
        f"**[{len(rows)} projects]({SITE})** using the [Lean proof assistant](https://lean-lang.org/) across "
        f"{len(subjects)} subjects, from constitutional amendments to quantum physics.",
        "",
        f"[Explore the site]({SITE}) · [Browse collections]({SITE}collections/) · "
        "[Download JSON](projects.json) · [Contribute](CONTRIBUTING.md)",
        "",
        "## Contents",
        "",
        "- [Start with a question](#start-with-a-question)",
        "- [Reading lists](#reading-lists)",
        "- [Subjects](#subjects)",
        "- [Sources and reuse](#sources-and-reuse)",
        "",
        "## Start with a question",
        "",
        "- Can a trade satisfy the NBA salary cap? [Cap Lab](https://github.com/lblommesteyn/cap-lab-lean) compares a Lean model with a JavaScript implementation.",
        "- Can an amendment break an existing law? [LeanVidhan](https://github.com/Kuberwastaken/leanvidhan) replays changes to India's Constitution.",
        "- How should you combine AI judges that make similar mistakes? [JudgeFolio](https://github.com/Chao1208/judgefolio) applies portfolio theory.",
        "",
        "Open a scope link to share the project on WhatsApp, save its preview or copy a README badge linking to that entry.",
        "",
        "## Reading lists",
        "",
    ]
    for item in collections:
        title = item["title"]
        lines.append(f"- [{md(title)}]({SITE}collections/{item['slug']}/) · {item['description']}")
    lines.extend(["", "## Subjects", ""])
    for group, domains in GROUPS.items():
        links = []
        for domain in domains:
            n = sum(r["domain"] == domain for r in rows)
            if n:
                anchor = domain.lower().replace(" ", "-").replace("&", "")
                links.append(f"[{domain}](#{anchor}) ({n})")
        if links:
            lines.append(f"- **{group}** · " + " · ".join(links))
    lines.extend(["", "Entries describe what authors model and what they report checking. "
                  "Some projects contain open questions, partial proofs or teaching exercises. "
                  "We have not independently rebuilt the proofs. Select a project name to read its source "
                  "or use the scope link to see assumptions and limitations.", ""])
    for domains in GROUPS.values():
        for subject in domains:
            section = [r for r in rows if r["domain"] == subject]
            if not section:
                continue
            lines.extend([f"## {subject}", ""])
            for row in sorted(section, key=lambda x: x["name"].casefold()):
                repo = row["repo"]
                lines.append(f"- [{md(row['name'])}](https://github.com/{repo}) — "
                             f"{md(row['summary'])} [Scope]({SITE}p/{row['slug']}/)")
            lines.append("")
    lines.extend(["## Sources and reuse", "",
                  "The catalogue draws on primary project documentation, selected Lean files and "
                  "[Awesome Formal Law](https://github.com/lexifina/awesome-formal-law). "
                  "Each [project record](projects.json) links to its evidence and records a review date.",
                  "See also the [Lean community project directory](https://leanprover-community.github.io/lean_projects.html).",
                  "", "The directory was compiled with AI assistance. [Cite the dataset](CITATION.cff).",
                  "", "The catalogue data, README and original editorial content are dedicated to the public domain "
                  "under [CC0 1.0](LICENSE-DATA). Site code and scripts use the [MIT licence](LICENSE). Listed projects and their datasets "
                  "retain their own terms. See [Contributing](CONTRIBUTING.md) to add a project or correct an entry.", ""])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check without writing files")
    args = parser.parse_args()
    rows, collections = (json.loads((ROOT / f).read_text(encoding="utf-8"))
                         for f in ("projects.json", "collections.json"))
    validate(rows, collections)
    build(rows, collections, args.check)
    readme = ROOT / "README.md"
    content = generate(rows, collections)
    if args.check:
        require(readme.read_text(encoding="utf-8") == content,
                "Run python3 scripts/catalogue.py to refresh README.md")
    else:
        readme.write_text(content, encoding="utf-8")
    print(f"Checked {len(rows)} projects and {len(collections)} collections.")


if __name__ == "__main__":
    main()
