#!/bin/sh
# Run as the repository owner with an authenticated GitHub CLI.
set -eu
gh repo edit ukituki/awesome-proofs \
  --description "Real-world Lean projects in law, finance, science, AI and software. Search by subject and explore scope notes, examples and sources." \
  --homepage "https://ukituki.github.io/awesome-proofs/" \
  --add-topic "lean4,lean,formal-verification,theorem-proving,proof-assistant,formal-methods,legal-tech,rules-as-code,awesome,awesome-list,dataset"
