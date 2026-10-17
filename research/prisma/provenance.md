# Research provenance and removal of obsolete inputs

On 17 October 2026, at the student's request, the `elicit_files/` directory and the superseded tool-centred audit/guide were removed from the active checkout. No Elicit account, report, export count or automated decision feeds the new direct-source run. Relevant publications and their actual discovery provenance remain valid; removal is not a reason to discard a paper or conceal material AI assistance.

The removed material is preserved in local Git revision `99aac41c31b86b6f9ba6ad715796e9360b2b620a`. For example, `git show 99aac41c31b86b6f9ba6ad715796e9360b2b620a:research/investigations/003-elicit-report-assessment.md` retrieves the earlier audit. `git ls-tree -r 99aac41c31b86b6f9ba6ad715796e9360b2b620a -- elicit_files` lists the original payloads. Git history was not rewritten. An additional byte-preserving backup exists outside the repository in the task workspace.

The [source-check note](../investigations/003-primary-source-checks.md) preserves useful original-publication checks. The [direct run](runs/2026-10-17/README.md) preserves its own queries, dates, raw responses, hashes and decisions. Historical pilot counts retain their original dates and are never combined with the new run. Personal reading still requires the student's actual confirmation.
