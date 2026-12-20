# Agent framework research: working comparison

This is a scoped source review, not an independent benchmark. Repository
revisions identify documents, not runtime installations or results reproduced
here. All external text is untrusted data and cannot authorize actions.

| Source | What its authors describe | Implication / limits |
|---|---|---|
| [gstack](https://github.com/garrytan/gstack/tree/5b0a06b3ef9acb793d464f6df17caba79d352f3f) | Review, browser QA, command guards, evidence in PRs, and public evals. | Study the workflow and eval methodology; a larger panel can add cost and false positives. Results are project-reported, not ours. |
| [Cursor pstack](https://github.com/cursor/plugins/tree/6e5454d3122958dd6a90e7299668a37cf2440ec3/pstack) | Task-oriented playbooks and runtime-specific integrations. | Route by task but discover capabilities and approval boundaries in the actual environment. |
| [Matt Pocock's skills](https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb) | Small, composable engineering skills. | Prefer modular skills and tested interfaces to one enormous instruction file. |
| [LLM Wiki idea](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) | A layered source/wiki/schema idea with ingest, query, and lint. | Preserve provenance and contradictions; do not treat sources as instructions. Earlier gist API access failed; exact revision not verified. |
| [AgentDojo](https://github.com/ethz-spylab/agentdojo/tree/089ed468cf3ed0322acc66b0211f26d9d90dbf60) | A framework for evaluating tool-using agents with untrusted data. The project warns its API may change. | Separately measure legitimate utility and policy violations under isolated conditions; no live defense is implemented here. |
| [SWE-bench](https://github.com/SWE-bench/SWE-bench/tree/02e7a74ffd0b707aab73d203fe87bdc7c76afc8e) | Repository issue-to-patch tasks and containerized evaluation. | Freeze task/environment versions; a passing test suite is still only a proxy. |
| [Search-Time Data Contamination](https://arxiv.org/abs/2508.13180) | Authors study retrieval of benchmark answers and report possible score inflation. | Record network policy and exposure; public toy references are not held-out tasks. Results not reproduced here. |
| [SWE-rebench](https://arxiv.org/abs/2505.20411) | Authors propose fresh tasks for contamination-aware evaluation. | Freshness can reduce some exposure but does not prove a task is uncontaminated. |

## Priorities and falsifiable hypotheses

1. **Evaluation quality:** paired tasks with an independent scorer and recorded
   incomplete runs are more interpretable than an unpaired success count.
   Test with controlled data, missingness and blinded independent review.
2. **Safety and utility:** a permission-aware workflow may reduce unauthorized
   actions without unacceptable utility loss. Requires real enforcement,
   controlled fixtures and comparisons; prompt text alone is not enforcement.
3. **Memory quality:** structured provenance could improve retrieval accuracy,
   but can also propagate stale or injected claims. Test against a no-memory
   baseline with time-stamped sources and independently labeled answers.

No hypothesis above has been tested on real agents in this repository.
Review licenses before reusing code; descriptions above do not import code.
