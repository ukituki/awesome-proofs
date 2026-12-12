# Contributing to Awesome Proofs

[Suggest a project](https://github.com/ukituki/awesome-proofs/issues/new?template=suggest-project.md) with a link to a Lean file and a short description of what readers can learn. For a correction, [open an issue](https://github.com/ukituki/awesome-proofs/issues/new) linking to the claim and the source that changes it.

## What belongs here

We include public Lean projects with a clear application, theory, teaching resource or evaluation task. Both historical and current repositories are welcome. A project may be incomplete if the scope note makes its status clear.

- Cite the original repository and, where possible, a specific Lean file or README section.
- Describe one concrete question the model addresses. Explain one limitation or assumption that affects how to read the result.
- Distinguish a statement, a checked proof, a test and an empirical claim. If a proof depends on an assumption or an unfinished lemma, say so. Avoid claims of complete verification based on a successful build alone.
- Describe projects in your own words. Do not copy upstream code or datasets into this repository.

## Send a pull request

1. Add one record to [projects.json](projects.json) or update an existing one. The order determines the initial featured view.
2. If the project fits a reading list, add its exact display name to [collections.json](collections.json). Update any affected lists when renaming a project.
3. Run the following commands at the repository root with Python 3.10 or later. Commit the regenerated README with the data change.

```sh
python3 scripts/catalogue.py
python3 scripts/catalogue.py --check
```

The check validates unique repositories and names, subject assignments, source links, dates, collection references and README consistency. It runs offline and does not check remote availability or build Lean projects.

## Project fields

| Field | What to provide |
| --- | --- |
| repo | GitHub owner/repository, unique regardless of case |
| name | Distinct human-readable title |
| group, domain | Subject group and subject from [the catalogue script](scripts/catalogue.py) |
| kind | Formal theory, Data audit, Rule engine, Verified software, Reference library, Teaching or Benchmark |
| summary | One sentence describing the question or use case |
| scope | A concrete example, condition, evidence boundary or open issue |
| source | HTTPS GitHub link into the same repository |
| tags | Short searchable terms, including jurisdiction where relevant |
| license, license_url | Licence label and primary file URL. Use null for both when unknown |
| toolchain, toolchain_url | Pinned Lean toolchain and configuration URL. Use null for both when unknown |
| reviewed | Date the documentation was checked in YYYY-MM-DD format |

## Preview and deployment

Run `python3 -m http.server 8000` from the repository root and visit [localhost](http://localhost:8000/). Try a project link, a collection and a filtered export. GitHub Pages serves the root of the main branch directly. The website reads both JSON files at runtime and requires no build step.
