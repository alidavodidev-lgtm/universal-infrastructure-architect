---
name: universal-infrastructure-architect
description: Select, compare, or review software infrastructure and system architecture against real constraints. Use for explicit technology decisions involving APIs, data movement, storage, messaging, deployment, or system reliability. Routine feature changes and visual design do not trigger this workflow.
---

# Universal Infrastructure Architect

## Scope and notice

Honor the user's scope, existing decisions, and applicable project instructions. Keep a mandated stack fixed unless the user asks to revisit it. Before the first tool action for this workflow, briefly state the decision in scope and the work you will do. For a chat-only response, put that notice before the analysis. If several skills apply, give one combined notice. A notice is informational and routine authorized work proceeds immediately.

## Choose the smallest workflow

- **Question or narrow selection:** Answer from known constraints, compare the viable options, and identify the decisive trade-off. Read a domain reference only if it materially improves the answer.
- **Design, review, or migration:** Inspect the relevant entry points and existing decisions, then use [decision workflow](references/decisions.md) and only the matching references below. Separate observed problems from risks and assumptions. A design or review request authorizes its requested deliverable.
- **Implementation:** Apply the requested slice in the current stack. Reuse project tools and run the narrowest verification that exercises the changed path. Treat adoption, migration, or deployment beyond that slice as a separate decision.

Keep arbitrary language preferences out of candidate discovery. Factor runtime, platform, team support, and available bindings into feasibility when those constraints matter. Start from the incumbent or simplest option. Compare two or three credible candidates when there is a real decision, stopping once the evidence answers it. Ask only when the unresolved choice materially changes the outcome and cannot be safely assumed.

## Load by decision

- [Data exchange](references/data-exchange.md) for serialization, compression, networking, API contracts, messaging, and streaming.
- [Data platforms](references/data-platforms.md) for databases, storage, search, caching, and pipelines.
- [Runtime and delivery](references/runtime-delivery.md) for architecture patterns, distributed coordination, runtime, traffic, cloud, and deployment.
- [Reliability and security](references/reliability-security.md) for defense, observability, recovery, quality, and governance.
- [Specialized workloads](references/specialized-workloads.md) for performance, client runtime, market data, AI, media, and embedded systems.
- [Technology evidence record](references/technology-record.md) for a requested catalog or reusable evidence.
- [Companion skills](references/companion-skills.md) only when a named skill can fill a gap or the user requests recommendations.

## Catalog, validation, and maintenance

For a specialist question, use the [28-topic index](references/topic-index.md) or one bounded lookup in the [catalog tools](references/catalog-tools.md). For an architecture decision, use the decision workflow to filter hard constraints before any comparison. Use [solution patterns](patterns/index.md) and the verification steps only for the relevant workload. For requested catalog updates, follow the on-demand evidence refresh in catalog tools.

## Work and cost boundaries

Stop discovery after the relevant decision is supportable. Use measurements already available. Establish a budget and an explicit stopping condition before a requested benchmark or deeper audit. Keep research focused on material unknowns and verify current product and version claims against primary sources when required. Prefer existing local tooling and skip new services, packages, background jobs, and paid calls without task authorization.

This skill owns system-level choices and service boundaries. FXCRUX Design DNA owns interaction and visual direction. When an assignment spans both, establish one lead workflow and exchange only the constraints or decisions the other needs. Avoid duplicate discovery and verification. Use an installed companion skill only for a concrete, in-scope subtask, name it before use, and reuse its result. Companion guidance is advisory within that subtask. Avoid recursive skill activation. Links are recommendations, not execution or installation instructions.

Deliver the requested decision, evidence, or change. Include material assumptions, the main trade-off, and the smallest meaningful verification when relevant.
