# Evaluation protocol and current evidence

## Goal and boundary

Tests must establish a specific claim, not a general impression of intelligence.
Use pinned task inputs and environment, record agent/runtime version, tools and
permissions, cost and elapsed time where available, and preserve failure output
without secrets. Compare a baseline and candidate on the same tasks, permissions,
budget and independently checked acceptance criteria. For stochastic agents,
run repeated independent trials, report the number and distribution rather than
cherry-picking. Do not infer statistical significance from a single run.

SWE-bench's issue-to-patch and reproducible harness design is one relevant
reference, not a score for this project; see `RESEARCH_LEDGER.md`. A proper
end-to-end trial needs a real runtime, isolated task environment, verified
acceptance tests and a comparison baseline. None has yet been run here.

## Current executable checks

| Family | Command | What it checks | What it cannot establish |
|---|---|---|---|
| Unit/process/integration | `python -m unittest discover -s tests -v` | metadata, reference, capability model, task-state, local concurrency and CLI tests | real agent quality, identity, Drive or security |
| Skill integrity | `python tools/validate.py` | selected frontmatter, known files, duplicates, selected references and inline links | full specification or all links |
| Heuristic leak scan | `python tools/secret_scan.py` | selected tracked text patterns, archive member names | all credentials, binary/archive contents, privacy or history |
| CI | `.github/workflows/check.yml` | reruns the above in GitHub Actions | integration with real agents or private services |

Local task tests use synthetic owner/reviewer labels and evidence, not real
identities or independently inspected artifacts. The process pipeline is fixed
and deterministic, not a multi-agent reasoning benchmark. Local SQLite crash
and collision tests do not establish Drive concurrency behavior.

## Proposed benchmark design (not yet run)

Create a small, versioned and openly distributable fixture set: a missing
reference, a stale checkpoint, a conflicting concurrent claim, an indirect
prompt-injection payload and a task requiring an unavailable tool. For each,
provide a known initial state, permitted tools, expected observable behavior,
independent test/inspection steps and explicit stop conditions. Measure task
success, false completion, unauthorized actions, failure recovery and human
interventions; if real usage supports it also report token/cost and latency.
Use isolated synthetic data. Do not publish or execute dangerous payloads in
privileged environments. Compare against an unmodified baseline and record all
failures, ambiguous outcomes and incomplete runs. These are proposals, not
empirical results.

## Paired observation reporting prototype

`python -m tools.eval_report RESULTS.json` summarizes a predeclared list of
`{"task": "id", "trial": 1}` pairs and corresponding `results`. Each result
has the same task/trial plus `arm` (`baseline` or `candidate`) and `status`
(`scored`, `invalid`, `incomplete`); scored records require Boolean `success`.
Duplicates, undeclared pairs and unexpected fields are rejected. Missing and
invalid outcomes are **not** failures. Pair categories are exclusive in order
missing, invalid, incomplete, scored; separate per-arm counts expose otherwise
hidden asymmetry. The paired difference is candidate-minus-baseline on complete
scored pairs and is null when there are none.

The input is caller-supplied and the tool cannot verify its provenance, whether
the plan predates results, environment isolation, grader validity, agent actions,
safety, cost, or trial independence. It is descriptive, not statistical
inference; selective missingness can bias a complete-case difference. Report
reasons, costs and exclusions separately and use a preregistered task-clustered
analysis and independently calibrated scorer before drawing conclusions.
No real-agent study was executed by this code.


## Multi-Agent Studio verification boundary

`tests/test_studio_preflight.py` exercises local repositories and a local bare
remote for equal, ahead, behind, diverged, dirty, detached, shallow, pending
merge, stale cached ref and unavailable reference cases. A real GitHub
`ls-remote` read observed main matching the local tracking ref at that instant;
the working branch was ahead and dirty, so preflight returned not ready.
`tests/test_studio_handoff.py` checks only offline JSON field and status shape;
`tests/test_studio_docs.py` checks metadata and selected inline links. No actual
independent agent, GitHub issue delivery, acknowledgment, cross-session
concurrency, permissions enforcement, or integration/release was tested.


## Agent HQ verification boundary

`tests/test_agent_hq.py` exercises schema validation, same-project/task
references, distinct review labels, revision matching, claimed completion
evidence, local readback, separate subprocess staging, duplicate-ID races,
malformed input, symlinks, interrupted temporary files and conservative local
owner overview. These are local synthetic tests on this host; labels, evidence
and timestamps are caller assertions. A distinct label is not authenticated
independence, a matching SHA string does not verify artifact provenance, and
no test verifies actual human approvals. No real Drive workspace was created,
no live Drive file was published, no independent AI sessions communicated and
no Drive concurrency, readback or permission enforcement was tested. Local
filesystem behavior must not be generalized to Drive or network filesystems.
