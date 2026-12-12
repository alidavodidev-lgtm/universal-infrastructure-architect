# Companion skills

Use the installed skill matching the subtask. The publisher links support discovery and inspection. Vendor skills apply after the relevant platform is fixed. When no skill matches, use the relevant domain reference and primary documentation.

| Subtask | Skill or collection | Use when |
|---|---|---|
| PostgreSQL schema, query, index, and connection review | [Supabase Postgres Best Practices](https://github.com/supabase/agent-skills#available-skills) | PostgreSQL already fits and the question is about its design or operation. |
| Supabase Auth, RLS, Realtime or storage | [Supabase](https://github.com/supabase/agent-skills#available-skills) | Supabase is in the chosen stack. |
| Terraform code and modules | [HashiCorp Terraform skill catalog](https://github.com/hashicorp/agent-skills/blob/main/SKILLS.md) | Terraform is authorized and the decision reaches provider or HCL implementation. |
| AWS-specific design and operations | [Agent Plugins for AWS](https://github.com/awslabs/agent-plugins) | An AWS dependency is fixed or AWS is an explicit comparison candidate. Select one skill from the catalog. |
| Azure or Foundry architecture and observability | [Microsoft Skills](https://github.com/microsoft/skills) | The deliverable concerns a named Azure or Foundry capability. |
| Defensive patch and risk review | [Codex Security](https://developers.openai.com/codex/security) | The user requests defensive security review or a relevant risk merits a focused specialist review. Discover the specific installed skill. |
| React or Next.js performance | [Vercel React Best Practices](https://github.com/vercel-labs/agent-skills#react-best-practices) | React or Next.js is already chosen and rendering or data-fetching behavior matters. |
| Product interaction and visual direction | FXCRUX Design DNA, when installed alongside this skill | The user also requests a product-specific UI or UX decision. Hand off the platform, latency, and integration constraints. |

For API formats, brokers, compression, and observability across vendors, begin with the linked domain reference and project documentation. A platform plugin is optional when the decision remains vendor-neutral.
