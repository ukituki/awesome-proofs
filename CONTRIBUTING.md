# Contributing to Awesome Proofs

[Suggest a project](https://github.com/ukituki/awesome-proofs/issues/new?template=suggest-project.yml) with a link to a Lean file and a short description of what readers can learn. For a correction, [open an issue](https://github.com/ukituki/awesome-proofs/issues/new) linking to the claim and the source that changes it.

If the project fields look like a lot, open an issue and a maintainer will write the entry.

## What belongs here

We include public Lean projects with a clear application, theory, teaching resource or evaluation task. Both historical and current repositories are welcome. A project may be incomplete if the scope note makes its status clear.

- Cite the original repository and, where possible, a specific Lean file or README section.
- Describe one concrete question the model addresses. Explain one limitation or assumption that affects how to read the result.
- Distinguish a statement, a checked proof, a test and an empirical claim. If a proof depends on an assumption or an unfinished lemma, say so. Avoid claims of complete verification based on a successful build alone.
- Describe projects in your own words. Do not copy upstream code or datasets into this repository.

## Send a pull request

1. Add one record to [projects.json](projects.json) or update an existing one. The order determines the initial featured view.
2. If the project fits a reading list, add its exact display name to [collections.json](collections.json). Update any affected lists when renaming a project.
3. Run the following commands at the repository root with Python 3.10 or later. Commit the generated pages, images and README with the data change. Keep slugs stable when renaming a project.

```sh
# When adding or changing card text, install Pillow and DejaVu Sans first
python3 scripts/cards.py
python3 scripts/catalogue.py
python3 scripts/catalogue.py --check
python3 scripts/check_links.py
```

The check validates unique repositories and names, subject assignments, source links, dates, collection references and README consistency. It runs offline and does not check remote availability or build Lean projects.

## Project fields

| Field | What to provide |
| --- | --- |
| repo | GitHub owner/repository, unique regardless of case |
| slug | Permanent lowercase URL segment with hyphens |
| question | A specific question for the preview ending in a question mark |
| prompt | A reading exercise specific to this project |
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
| links | Optional. A list of objects with label, url and kind, shown in an "Elsewhere" section on the project page. url must be https, kind is one of site, post, paper, video or docs, and URLs must not repeat. Use it only when a link adds value, such as an official project site, an announcement by the author, or a paper. Links never replace inspectable Lean source: repo and source still point to the repository |

## Preview and deployment

Run `python3 -m http.server 8000` from the repository root and visit [localhost](http://localhost:8000/). Try a project link, a collection and a filtered export. GitHub Pages serves the root of the main branch directly. All directory pages are prebuilt. The explorer reads the JSON files for search and filters. Keep subjects in sync with [subjects.json](subjects.json). To remove a route, also remove its generated page and card, and consider a redirect for inbound links.

## Reuse

Submit original catalogue prose and data under [CC0](LICENSE-DATA), and code under [MIT](LICENSE). Upstream projects keep their own licences.

## Maintainer setup

- Run `sh scripts/repository.sh` with an authenticated GitHub CLI to apply the About fields. Under [repository settings](https://github.com/ukituki/awesome-proofs/settings), upload [the social preview](cards/repository.png).
- Verify the [URL-prefix property](https://search.google.com/search-console/) for `https://ukituki.github.io/awesome-proofs/` and submit [sitemap.xml](https://ukituki.github.io/awesome-proofs/sitemap.xml). The verification meta tag is in the generator. A project-level robots.txt cannot configure the entire github.io host.
- The [GoatCounter dashboard](https://ukituki.goatcounter.com/) uses the public site code in [share.js](share.js). No API key is needed. The site counts canonical paths and events for WhatsApp, native sharing, link and badge copying, and searches. Search terms and saved lists stay out of analytics. A click does not establish that a message was sent.
