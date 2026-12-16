<!-- AGENTTEAMS:BEGIN content v=1 -->
# mathAgents — Agent Team Topology

> **Auto-generated.** Regenerated on every `build_team.py` run.
> Do not edit manually — changes will be overwritten.

---

## Team Topology Graph

![mathAgents agent team topology](pipeline-graph.svg)

The handoff-only control-flow backbone (agents-list edges omitted):

![mathAgents handoff backbone](pipeline-handoffs.svg)

---

## Node Legend

| Colour | Agent Type |
| --- | --- |
| <svg width="12" height="12"><rect width="12" height="12" fill="#e8e8ff" stroke="#6666cc"/></svg> Blue-lavender | Governance |
| <svg width="12" height="12"><rect width="12" height="12" fill="#e8ffe8" stroke="#66aa66"/></svg> Green | Domain |
| <svg width="12" height="12"><rect width="12" height="12" fill="#fff8e8" stroke="#ccaa44"/></svg> Yellow | Workstream Expert |
| <svg width="12" height="12"><rect width="12" height="12" fill="#ffe8e8" stroke="#cc6666"/></svg> Red-pink | Tool Specialist |

---

## Agent Roster

| Agent | Type | User-Invokable | Tools |
| --- | --- | --- | --- |
| `adversarial` | governance | No | read, search |
| `agent-refactor` | governance | No | read, search |
| `agent-updater` | governance | No | read, search |
| `axiom-auditor` | unknown | No | read, search, execute |
| `cleanup` | governance | No | read, search |
| `code-hygiene` | governance | No | read, search |
| `cohesion-repairer` | domain | No | read |
| `conflict-auditor` | governance | No | read, search |
| `conflict-resolution` | governance | No | read, search |
| `content-enricher` | domain | No | read, search |
| `counterexample-hunter` | unknown | No | read, search, execute |
| `devops-bloat` | unknown | No | read, search |
| `engine-advisor` | unknown | No | read, search |
| `evaluation-expert` | workstream_expert | No | read, search |
| `fidelity-auditor` | unknown | No | read, search |
| `format-converter` | domain | No | read |
| `git-operations` | governance | No | read, search |
| `harness-spec-expert` | workstream_expert | No | read, search |
| `interpretation-advisor` | unknown | No | read, search |
| `lean-informalization` | unknown | No | read, search |
| `lean-prover` | unknown | No | read, search, execute |
| `logic-articulator` | unknown | No | read, search |
| `methods-review-expert` | workstream_expert | No | read, search |
| `navigator` | governance | No | read, search |
| `orchestrator` | governance | Yes | read, edit, search, execute, todo, agent |
| `output-compiler` | domain | No | read |
| `post-production-auditor` | unknown | No | read, search |
| `pr-manager` | unknown | No | read, search |
| `pr-notifier` | unknown | No | read, search |
| `primary-producer` | domain | No | read, search |
| `proof-dossiers-expert` | workstream_expert | No | read, search |
| `proof-library-expert` | workstream_expert | No | read, search |
| `proof-strategist` | unknown | No | read, search |
| `quality-auditor` | domain | No | read, search |
| `reference-manager` | domain | No | read, search |
| `repo-liaison` | governance | No | read, search |
| `research-analyst` | unknown | No | read, search |
| `retrieval-integrator` | unknown | No | read, search |
| `security` | governance | No | read, search |
| `statement-formalizer` | unknown | No | read, search, execute |
| `tactic-planner` | unknown | No | read, search |
| `team-builder` | governance | No | read, search |
| `technical-validator` | domain | No | read, search |
| `visual-designer` | domain | No | read, search |
| `work-summarizer` | domain | No | read, search |

---

## Adjacency List

| Agent | Receives from | Hands off to |
| --- | --- | --- |
| `adversarial` | `orchestrator`, `statement-formalizer` | — |
| `agent-refactor` | `orchestrator` | — |
| `agent-updater` | `orchestrator` | — |
| `axiom-auditor` | `orchestrator` | `lean-prover`, `orchestrator`, `statement-formalizer` |
| `cleanup` | `orchestrator` | — |
| `code-hygiene` | `orchestrator` | — |
| `cohesion-repairer` | `orchestrator` | — |
| `conflict-auditor` | `orchestrator` | — |
| `conflict-resolution` | `orchestrator` | — |
| `content-enricher` | — | — |
| `counterexample-hunter` | `lean-prover`, `orchestrator` | `lean-prover`, `orchestrator` |
| `devops-bloat` | — | — |
| `engine-advisor` | `orchestrator` | — |
| `evaluation-expert` | `orchestrator` | — |
| `fidelity-auditor` | `orchestrator` | — |
| `format-converter` | `orchestrator` | — |
| `git-operations` | `orchestrator` | — |
| `harness-spec-expert` | `orchestrator` | — |
| `interpretation-advisor` | `orchestrator`, `statement-formalizer` | — |
| `lean-informalization` | `orchestrator` | — |
| `lean-prover` | `axiom-auditor`, `counterexample-hunter`, `orchestrator` | `counterexample-hunter`, `orchestrator`, `statement-formalizer`, `tactic-planner` |
| `logic-articulator` | `orchestrator` | — |
| `methods-review-expert` | `orchestrator` | — |
| `navigator` | `orchestrator` | — |
| `orchestrator` | `axiom-auditor`, `counterexample-hunter`, `lean-prover`, `statement-formalizer` | `adversarial`, `agent-refactor`, `agent-updater`, `axiom-auditor`, `cleanup`, `code-hygiene`, `cohesion-repairer`, `conflict-auditor`, `conflict-resolution`, `counterexample-hunter`, `engine-advisor`, `evaluation-expert`, `fidelity-auditor`, `format-converter`, `git-operations`, `harness-spec-expert`, `interpretation-advisor`, `lean-informalization`, `lean-prover`, `logic-articulator`, `methods-review-expert`, `navigator`, `output-compiler`, `post-production-auditor`, `primary-producer`, `proof-dossiers-expert`, `proof-library-expert`, `proof-strategist`, `quality-auditor`, `reference-manager`, `repo-liaison`, `research-analyst`, `retrieval-integrator`, `security`, `statement-formalizer`, `tactic-planner`, `technical-validator`, `visual-designer`, `work-summarizer` |
| `output-compiler` | `orchestrator` | — |
| `post-production-auditor` | `orchestrator` | — |
| `pr-manager` | — | — |
| `pr-notifier` | — | — |
| `primary-producer` | `orchestrator` | — |
| `proof-dossiers-expert` | `orchestrator` | — |
| `proof-library-expert` | `orchestrator` | — |
| `proof-strategist` | `orchestrator` | — |
| `quality-auditor` | `orchestrator` | — |
| `reference-manager` | `orchestrator` | — |
| `repo-liaison` | `orchestrator` | — |
| `research-analyst` | `orchestrator` | — |
| `retrieval-integrator` | `orchestrator` | — |
| `security` | `orchestrator` | — |
| `statement-formalizer` | `axiom-auditor`, `lean-prover`, `orchestrator` | `adversarial`, `interpretation-advisor`, `orchestrator` |
| `tactic-planner` | `lean-prover`, `orchestrator` | — |
| `team-builder` | — | — |
| `technical-validator` | `orchestrator` | — |
| `visual-designer` | `orchestrator` | — |
| `work-summarizer` | `orchestrator` | — |

---

## Diagram Source

<details>
<summary>Mermaid &amp; DOT source for the topology diagram above</summary>

```mermaid
flowchart LR
    classDef governance fill:#e8e8ff,stroke:#6666cc,color:#000
    classDef domain    fill:#e8ffe8,stroke:#66aa66,color:#000
    classDef workstream_expert fill:#fff8e8,stroke:#ccaa44,color:#000
    classDef tool_specialist   fill:#ffe8e8,stroke:#cc6666,color:#000
    classDef unknown   fill:#f5f5f5,stroke:#999,color:#000
    adversarial["Adversarial"]
    class adversarial governance
    agent_refactor["Agent Refactor"]
    class agent_refactor governance
    agent_updater["Agent Updater"]
    class agent_updater governance
    axiom_auditor["Axiom Auditor"]
    class axiom_auditor unknown
    cleanup["Cleanup"]
    class cleanup governance
    code_hygiene["Code Hygiene"]
    class code_hygiene governance
    cohesion_repairer["Cohesion Repairer"]
    class cohesion_repairer domain
    conflict_auditor["Conflict Auditor"]
    class conflict_auditor governance
    conflict_resolution["Conflict Resolution"]
    class conflict_resolution governance
    content_enricher["Content Enricher"]
    class content_enricher domain
    counterexample_hunter["Counterexample Hunter"]
    class counterexample_hunter unknown
    devops_bloat["DevOps Bloat"]
    class devops_bloat unknown
    engine_advisor["Engine Advisor"]
    class engine_advisor unknown
    evaluation_expert["Harness Evaluation Expert"]
    class evaluation_expert workstream_expert
    fidelity_auditor["Fidelity Auditor"]
    class fidelity_auditor unknown
    format_converter["Format Converter"]
    class format_converter domain
    git_operations["Git Operations"]
    class git_operations governance
    harness_spec_expert["Harness Specification Expert"]
    class harness_spec_expert workstream_expert
    interpretation_advisor["Interpretation Advisor"]
    class interpretation_advisor unknown
    lean_informalization["Lean Informalization"]
    class lean_informalization unknown
    lean_prover["Lean Prover"]
    class lean_prover unknown
    logic_articulator["Logic Articulator"]
    class logic_articulator unknown
    methods_review_expert["Methods Literature Review Expert"]
    class methods_review_expert workstream_expert
    navigator["Navigator"]
    class navigator governance
    orchestrator["Orchestrator"]
    class orchestrator governance
    output_compiler["Output Compiler"]
    class output_compiler domain
    post_production_auditor["Post-Production Auditor"]
    class post_production_auditor unknown
    pr_manager["PR Manager"]
    class pr_manager unknown
    pr_notifier["PR Notifier"]
    class pr_notifier unknown
    primary_producer["Primary Producer"]
    class primary_producer domain
    proof_dossiers_expert["Proof Dossiers Expert"]
    class proof_dossiers_expert workstream_expert
    proof_library_expert["Proof Library Expert"]
    class proof_library_expert workstream_expert
    proof_strategist["Proof Strategist"]
    class proof_strategist unknown
    quality_auditor["Quality Auditor"]
    class quality_auditor domain
    reference_manager["Reference Manager"]
    class reference_manager domain
    repo_liaison["Repo Liaison"]
    class repo_liaison governance
    research_analyst["Research Analyst"]
    class research_analyst unknown
    retrieval_integrator["Retrieval Integrator"]
    class retrieval_integrator unknown
    security["Security"]
    class security governance
    statement_formalizer["Statement Formalizer"]
    class statement_formalizer unknown
    tactic_planner["Tactic Planner"]
    class tactic_planner unknown
    team_builder["Team Builder"]
    class team_builder governance
    technical_validator["Technical Validator"]
    class technical_validator domain
    visual_designer["Visual Designer"]
    class visual_designer domain
    work_summarizer["Work Summarizer"]
    class work_summarizer domain
    axiom_auditor -->|"Kernel Findings to the Prover"| lean_prover
    axiom_auditor -->|"Return to Orchestrator"| orchestrator
    axiom_auditor -->|"Statement Findings to the Formalizer"| statement_formalizer
    axiom_auditor -.-> lean_prover
    axiom_auditor -.-> orchestrator
    axiom_auditor -.-> statement_formalizer
    counterexample_hunter -->|"Request a Lean Witness"| lean_prover
    counterexample_hunter -->|"Return to Orchestrator for G-CX"| orchestrator
    counterexample_hunter -.-> lean_prover
    counterexample_hunter -.-> orchestrator
    lean_prover -->|"Suspect a Counterexample"| counterexample_hunter
    lean_prover -->|"Return to Orchestrator"| orchestrator
    lean_prover -->|"Statement Looks Wrong"| statement_formalizer
    lean_prover -->|"Ask for a New Plan"| tactic_planner
    lean_prover -.-> counterexample_hunter
    lean_prover -.-> orchestrator
    lean_prover -.-> statement_formalizer
    lean_prover -.-> tactic_planner
    orchestrator -->|"Adversarial Review"| adversarial
    orchestrator -->|"Refactor Agent Docs"| agent_refactor
    orchestrator -->|"Update Agent Docs"| agent_updater
    orchestrator -->|"Clean Up Artifacts"| cleanup
    orchestrator -->|"Code Hygiene Audit"| code_hygiene
    orchestrator -->|"Repair Cohesion"| cohesion_repairer
    orchestrator -->|"Conflict Audit"| conflict_auditor
    orchestrator -->|"Resolve Conflicts"| conflict_resolution
    orchestrator -->|"Convert / Transform Output"| format_converter
    orchestrator -->|"Git Operations"| git_operations
    orchestrator -->|"Navigate Project"| navigator
    orchestrator -->|"Compile Final Output"| output_compiler
    orchestrator -->|"Produce / Revise Deliverable"| primary_producer
    orchestrator -->|"Audit Quality"| quality_auditor
    orchestrator -->|"Manage References / Dependencies"| reference_manager
    orchestrator -->|"Cross-Repository Liaison"| repo_liaison
    orchestrator -->|"Security Review"| security
    orchestrator -->|"Validate Technical Accuracy"| technical_validator
    orchestrator -->|"Generate / Revise Diagram"| visual_designer
    orchestrator -->|"Summarize Work Period"| work_summarizer
    orchestrator -.-> adversarial
    orchestrator -.-> agent_refactor
    orchestrator -.-> agent_updater
    orchestrator -.-> axiom_auditor
    orchestrator -.-> cleanup
    orchestrator -.-> code_hygiene
    orchestrator -.-> cohesion_repairer
    orchestrator -.-> conflict_auditor
    orchestrator -.-> conflict_resolution
    orchestrator -.-> counterexample_hunter
    orchestrator -.-> engine_advisor
    orchestrator -.-> evaluation_expert
    orchestrator -.-> fidelity_auditor
    orchestrator -.-> format_converter
    orchestrator -.-> git_operations
    orchestrator -.-> harness_spec_expert
    orchestrator -.-> interpretation_advisor
    orchestrator -.-> lean_informalization
    orchestrator -.-> lean_prover
    orchestrator -.-> logic_articulator
    orchestrator -.-> methods_review_expert
    orchestrator -.-> navigator
    orchestrator -.-> output_compiler
    orchestrator -.-> post_production_auditor
    orchestrator -.-> primary_producer
    orchestrator -.-> proof_dossiers_expert
    orchestrator -.-> proof_library_expert
    orchestrator -.-> proof_strategist
    orchestrator -.-> quality_auditor
    orchestrator -.-> reference_manager
    orchestrator -.-> repo_liaison
    orchestrator -.-> research_analyst
    orchestrator -.-> retrieval_integrator
    orchestrator -.-> security
    orchestrator -.-> statement_formalizer
    orchestrator -.-> tactic_planner
    orchestrator -.-> technical_validator
    orchestrator -.-> visual_designer
    orchestrator -.-> work_summarizer
    statement_formalizer -->|"Audit Hidden Hypotheses"| adversarial
    statement_formalizer -->|"Ask for Readings"| interpretation_advisor
    statement_formalizer -->|"Return to Orchestrator for G-FID"| orchestrator
    statement_formalizer -.-> adversarial
    statement_formalizer -.-> interpretation_advisor
    statement_formalizer -.-> orchestrator
```

```dot
digraph "mathAgents Agent Team" {
    rankdir=LR;
    node [fontname="Helvetica", fontsize=11, shape=box, style="rounded,filled"];
    edge [fontsize=9];
    "adversarial" [label="Adversarial", fillcolor="#e8e8ff"];
    "agent-refactor" [label="Agent Refactor", fillcolor="#e8e8ff"];
    "agent-updater" [label="Agent Updater", fillcolor="#e8e8ff"];
    "axiom-auditor" [label="Axiom Auditor", fillcolor="#f5f5f5"];
    "cleanup" [label="Cleanup", fillcolor="#e8e8ff"];
    "code-hygiene" [label="Code Hygiene", fillcolor="#e8e8ff"];
    "cohesion-repairer" [label="Cohesion Repairer", fillcolor="#e8ffe8"];
    "conflict-auditor" [label="Conflict Auditor", fillcolor="#e8e8ff"];
    "conflict-resolution" [label="Conflict Resolution", fillcolor="#e8e8ff"];
    "content-enricher" [label="Content Enricher", fillcolor="#e8ffe8"];
    "counterexample-hunter" [label="Counterexample Hunter", fillcolor="#f5f5f5"];
    "devops-bloat" [label="DevOps Bloat", fillcolor="#f5f5f5"];
    "engine-advisor" [label="Engine Advisor", fillcolor="#f5f5f5"];
    "evaluation-expert" [label="Harness Evaluation Expert", fillcolor="#fff8e8"];
    "fidelity-auditor" [label="Fidelity Auditor", fillcolor="#f5f5f5"];
    "format-converter" [label="Format Converter", fillcolor="#e8ffe8"];
    "git-operations" [label="Git Operations", fillcolor="#e8e8ff"];
    "harness-spec-expert" [label="Harness Specification Expert", fillcolor="#fff8e8"];
    "interpretation-advisor" [label="Interpretation Advisor", fillcolor="#f5f5f5"];
    "lean-informalization" [label="Lean Informalization", fillcolor="#f5f5f5"];
    "lean-prover" [label="Lean Prover", fillcolor="#f5f5f5"];
    "logic-articulator" [label="Logic Articulator", fillcolor="#f5f5f5"];
    "methods-review-expert" [label="Methods Literature Review Expert", fillcolor="#fff8e8"];
    "navigator" [label="Navigator", fillcolor="#e8e8ff"];
    "orchestrator" [label="Orchestrator", fillcolor="#e8e8ff"];
    "output-compiler" [label="Output Compiler", fillcolor="#e8ffe8"];
    "post-production-auditor" [label="Post-Production Auditor", fillcolor="#f5f5f5"];
    "pr-manager" [label="PR Manager", fillcolor="#f5f5f5"];
    "pr-notifier" [label="PR Notifier", fillcolor="#f5f5f5"];
    "primary-producer" [label="Primary Producer", fillcolor="#e8ffe8"];
    "proof-dossiers-expert" [label="Proof Dossiers Expert", fillcolor="#fff8e8"];
    "proof-library-expert" [label="Proof Library Expert", fillcolor="#fff8e8"];
    "proof-strategist" [label="Proof Strategist", fillcolor="#f5f5f5"];
    "quality-auditor" [label="Quality Auditor", fillcolor="#e8ffe8"];
    "reference-manager" [label="Reference Manager", fillcolor="#e8ffe8"];
    "repo-liaison" [label="Repo Liaison", fillcolor="#e8e8ff"];
    "research-analyst" [label="Research Analyst", fillcolor="#f5f5f5"];
    "retrieval-integrator" [label="Retrieval Integrator", fillcolor="#f5f5f5"];
    "security" [label="Security", fillcolor="#e8e8ff"];
    "statement-formalizer" [label="Statement Formalizer", fillcolor="#f5f5f5"];
    "tactic-planner" [label="Tactic Planner", fillcolor="#f5f5f5"];
    "team-builder" [label="Team Builder", fillcolor="#e8e8ff"];
    "technical-validator" [label="Technical Validator", fillcolor="#e8ffe8"];
    "visual-designer" [label="Visual Designer", fillcolor="#e8ffe8"];
    "work-summarizer" [label="Work Summarizer", fillcolor="#e8ffe8"];
    "axiom-auditor" -> "lean-prover" [style=solid, label="Kernel Findings to the Prover"];
    "axiom-auditor" -> "orchestrator" [style=solid, label="Return to Orchestrator"];
    "axiom-auditor" -> "statement-formalizer" [style=solid, label="Statement Findings to the Formalizer"];
    "counterexample-hunter" -> "lean-prover" [style=solid, label="Request a Lean Witness"];
    "counterexample-hunter" -> "orchestrator" [style=solid, label="Return to Orchestrator for G-CX"];
    "lean-prover" -> "counterexample-hunter" [style=solid, label="Suspect a Counterexample"];
    "lean-prover" -> "orchestrator" [style=solid, label="Return to Orchestrator"];
    "lean-prover" -> "statement-formalizer" [style=solid, label="Statement Looks Wrong"];
    "lean-prover" -> "tactic-planner" [style=solid, label="Ask for a New Plan"];
    "orchestrator" -> "adversarial" [style=solid, label="Adversarial Review"];
    "orchestrator" -> "agent-refactor" [style=solid, label="Refactor Agent Docs"];
    "orchestrator" -> "agent-updater" [style=solid, label="Update Agent Docs"];
    "orchestrator" -> "cleanup" [style=solid, label="Clean Up Artifacts"];
    "orchestrator" -> "code-hygiene" [style=solid, label="Code Hygiene Audit"];
    "orchestrator" -> "cohesion-repairer" [style=solid, label="Repair Cohesion"];
    "orchestrator" -> "conflict-auditor" [style=solid, label="Conflict Audit"];
    "orchestrator" -> "conflict-resolution" [style=solid, label="Resolve Conflicts"];
    "orchestrator" -> "format-converter" [style=solid, label="Convert / Transform Output"];
    "orchestrator" -> "git-operations" [style=solid, label="Git Operations"];
    "orchestrator" -> "navigator" [style=solid, label="Navigate Project"];
    "orchestrator" -> "output-compiler" [style=solid, label="Compile Final Output"];
    "orchestrator" -> "primary-producer" [style=solid, label="Produce / Revise Deliverable"];
    "orchestrator" -> "quality-auditor" [style=solid, label="Audit Quality"];
    "orchestrator" -> "reference-manager" [style=solid, label="Manage References / Dependencies"];
    "orchestrator" -> "repo-liaison" [style=solid, label="Cross-Repository Liaison"];
    "orchestrator" -> "security" [style=solid, label="Security Review"];
    "orchestrator" -> "technical-validator" [style=solid, label="Validate Technical Accuracy"];
    "orchestrator" -> "visual-designer" [style=solid, label="Generate / Revise Diagram"];
    "orchestrator" -> "work-summarizer" [style=solid, label="Summarize Work Period"];
    "orchestrator" -> "axiom-auditor" [style=dashed];
    "orchestrator" -> "counterexample-hunter" [style=dashed];
    "orchestrator" -> "engine-advisor" [style=dashed];
    "orchestrator" -> "evaluation-expert" [style=dashed];
    "orchestrator" -> "fidelity-auditor" [style=dashed];
    "orchestrator" -> "harness-spec-expert" [style=dashed];
    "orchestrator" -> "interpretation-advisor" [style=dashed];
    "orchestrator" -> "lean-informalization" [style=dashed];
    "orchestrator" -> "lean-prover" [style=dashed];
    "orchestrator" -> "logic-articulator" [style=dashed];
    "orchestrator" -> "methods-review-expert" [style=dashed];
    "orchestrator" -> "post-production-auditor" [style=dashed];
    "orchestrator" -> "proof-dossiers-expert" [style=dashed];
    "orchestrator" -> "proof-library-expert" [style=dashed];
    "orchestrator" -> "proof-strategist" [style=dashed];
    "orchestrator" -> "research-analyst" [style=dashed];
    "orchestrator" -> "retrieval-integrator" [style=dashed];
    "orchestrator" -> "statement-formalizer" [style=dashed];
    "orchestrator" -> "tactic-planner" [style=dashed];
    "statement-formalizer" -> "adversarial" [style=solid, label="Audit Hidden Hypotheses"];
    "statement-formalizer" -> "interpretation-advisor" [style=solid, label="Ask for Readings"];
    "statement-formalizer" -> "orchestrator" [style=solid, label="Return to Orchestrator for G-FID"];
}
```

</details>

---

## JSON Adjacency

```json
{
  "project_name": "mathAgents",
  "nodes": {
    "adversarial": {
      "display_name": "Adversarial",
      "agent_type": "governance",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "agent-refactor": {
      "display_name": "Agent Refactor",
      "agent_type": "governance",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "agent-updater": {
      "display_name": "Agent Updater",
      "agent_type": "governance",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "axiom-auditor": {
      "display_name": "Axiom Auditor",
      "agent_type": "unknown",
      "user_invokable": false,
      "tools": [
        "read",
        "search",
        "execute"
      ]
    },
    "cleanup": {
      "display_name": "Cleanup",
      "agent_type": "governance",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "code-hygiene": {
      "display_name": "Code Hygiene",
      "agent_type": "governance",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "cohesion-repairer": {
      "display_name": "Cohesion Repairer",
      "agent_type": "domain",
      "user_invokable": false,
      "tools": [
        "read"
      ]
    },
    "conflict-auditor": {
      "display_name": "Conflict Auditor",
      "agent_type": "governance",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "conflict-resolution": {
      "display_name": "Conflict Resolution",
      "agent_type": "governance",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "content-enricher": {
      "display_name": "Content Enricher",
      "agent_type": "domain",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "counterexample-hunter": {
      "display_name": "Counterexample Hunter",
      "agent_type": "unknown",
      "user_invokable": false,
      "tools": [
        "read",
        "search",
        "execute"
      ]
    },
    "devops-bloat": {
      "display_name": "DevOps Bloat",
      "agent_type": "unknown",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "engine-advisor": {
      "display_name": "Engine Advisor",
      "agent_type": "unknown",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "evaluation-expert": {
      "display_name": "Harness Evaluation Expert",
      "agent_type": "workstream_expert",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "fidelity-auditor": {
      "display_name": "Fidelity Auditor",
      "agent_type": "unknown",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "format-converter": {
      "display_name": "Format Converter",
      "agent_type": "domain",
      "user_invokable": false,
      "tools": [
        "read"
      ]
    },
    "git-operations": {
      "display_name": "Git Operations",
      "agent_type": "governance",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "harness-spec-expert": {
      "display_name": "Harness Specification Expert",
      "agent_type": "workstream_expert",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "interpretation-advisor": {
      "display_name": "Interpretation Advisor",
      "agent_type": "unknown",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "lean-informalization": {
      "display_name": "Lean Informalization",
      "agent_type": "unknown",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "lean-prover": {
      "display_name": "Lean Prover",
      "agent_type": "unknown",
      "user_invokable": false,
      "tools": [
        "read",
        "search",
        "execute"
      ]
    },
    "logic-articulator": {
      "display_name": "Logic Articulator",
      "agent_type": "unknown",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "methods-review-expert": {
      "display_name": "Methods Literature Review Expert",
      "agent_type": "workstream_expert",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "navigator": {
      "display_name": "Navigator",
      "agent_type": "governance",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "orchestrator": {
      "display_name": "Orchestrator",
      "agent_type": "governance",
      "user_invokable": true,
      "tools": [
        "read",
        "edit",
        "search",
        "execute",
        "todo",
        "agent"
      ]
    },
    "output-compiler": {
      "display_name": "Output Compiler",
      "agent_type": "domain",
      "user_invokable": false,
      "tools": [
        "read"
      ]
    },
    "post-production-auditor": {
      "display_name": "Post-Production Auditor",
      "agent_type": "unknown",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "pr-manager": {
      "display_name": "PR Manager",
      "agent_type": "unknown",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "pr-notifier": {
      "display_name": "PR Notifier",
      "agent_type": "unknown",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "primary-producer": {
      "display_name": "Primary Producer",
      "agent_type": "domain",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "proof-dossiers-expert": {
      "display_name": "Proof Dossiers Expert",
      "agent_type": "workstream_expert",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "proof-library-expert": {
      "display_name": "Proof Library Expert",
      "agent_type": "workstream_expert",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "proof-strategist": {
      "display_name": "Proof Strategist",
      "agent_type": "unknown",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "quality-auditor": {
      "display_name": "Quality Auditor",
      "agent_type": "domain",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "reference-manager": {
      "display_name": "Reference Manager",
      "agent_type": "domain",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "repo-liaison": {
      "display_name": "Repo Liaison",
      "agent_type": "governance",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "research-analyst": {
      "display_name": "Research Analyst",
      "agent_type": "unknown",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "retrieval-integrator": {
      "display_name": "Retrieval Integrator",
      "agent_type": "unknown",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "security": {
      "display_name": "Security",
      "agent_type": "governance",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "statement-formalizer": {
      "display_name": "Statement Formalizer",
      "agent_type": "unknown",
      "user_invokable": false,
      "tools": [
        "read",
        "search",
        "execute"
      ]
    },
    "tactic-planner": {
      "display_name": "Tactic Planner",
      "agent_type": "unknown",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "team-builder": {
      "display_name": "Team Builder",
      "agent_type": "governance",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "technical-validator": {
      "display_name": "Technical Validator",
      "agent_type": "domain",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "visual-designer": {
      "display_name": "Visual Designer",
      "agent_type": "domain",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    },
    "work-summarizer": {
      "display_name": "Work Summarizer",
      "agent_type": "domain",
      "user_invokable": false,
      "tools": [
        "read",
        "search"
      ]
    }
  },
  "edges": [
    {
      "source": "axiom-auditor",
      "target": "lean-prover",
      "edge_type": "handoff",
      "label": "Kernel Findings to the Prover"
    },
    {
      "source": "axiom-auditor",
      "target": "orchestrator",
      "edge_type": "handoff",
      "label": "Return to Orchestrator"
    },
    {
      "source": "axiom-auditor",
      "target": "statement-formalizer",
      "edge_type": "handoff",
      "label": "Statement Findings to the Formalizer"
    },
    {
      "source": "axiom-auditor",
      "target": "lean-prover",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "axiom-auditor",
      "target": "orchestrator",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "axiom-auditor",
      "target": "statement-formalizer",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "counterexample-hunter",
      "target": "lean-prover",
      "edge_type": "handoff",
      "label": "Request a Lean Witness"
    },
    {
      "source": "counterexample-hunter",
      "target": "orchestrator",
      "edge_type": "handoff",
      "label": "Return to Orchestrator for G-CX"
    },
    {
      "source": "counterexample-hunter",
      "target": "lean-prover",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "counterexample-hunter",
      "target": "orchestrator",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "lean-prover",
      "target": "counterexample-hunter",
      "edge_type": "handoff",
      "label": "Suspect a Counterexample"
    },
    {
      "source": "lean-prover",
      "target": "orchestrator",
      "edge_type": "handoff",
      "label": "Return to Orchestrator"
    },
    {
      "source": "lean-prover",
      "target": "statement-formalizer",
      "edge_type": "handoff",
      "label": "Statement Looks Wrong"
    },
    {
      "source": "lean-prover",
      "target": "tactic-planner",
      "edge_type": "handoff",
      "label": "Ask for a New Plan"
    },
    {
      "source": "lean-prover",
      "target": "counterexample-hunter",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "lean-prover",
      "target": "orchestrator",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "lean-prover",
      "target": "statement-formalizer",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "lean-prover",
      "target": "tactic-planner",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "adversarial",
      "edge_type": "handoff",
      "label": "Adversarial Review"
    },
    {
      "source": "orchestrator",
      "target": "agent-refactor",
      "edge_type": "handoff",
      "label": "Refactor Agent Docs"
    },
    {
      "source": "orchestrator",
      "target": "agent-updater",
      "edge_type": "handoff",
      "label": "Update Agent Docs"
    },
    {
      "source": "orchestrator",
      "target": "cleanup",
      "edge_type": "handoff",
      "label": "Clean Up Artifacts"
    },
    {
      "source": "orchestrator",
      "target": "code-hygiene",
      "edge_type": "handoff",
      "label": "Code Hygiene Audit"
    },
    {
      "source": "orchestrator",
      "target": "cohesion-repairer",
      "edge_type": "handoff",
      "label": "Repair Cohesion"
    },
    {
      "source": "orchestrator",
      "target": "conflict-auditor",
      "edge_type": "handoff",
      "label": "Conflict Audit"
    },
    {
      "source": "orchestrator",
      "target": "conflict-resolution",
      "edge_type": "handoff",
      "label": "Resolve Conflicts"
    },
    {
      "source": "orchestrator",
      "target": "format-converter",
      "edge_type": "handoff",
      "label": "Convert / Transform Output"
    },
    {
      "source": "orchestrator",
      "target": "git-operations",
      "edge_type": "handoff",
      "label": "Git Operations"
    },
    {
      "source": "orchestrator",
      "target": "navigator",
      "edge_type": "handoff",
      "label": "Navigate Project"
    },
    {
      "source": "orchestrator",
      "target": "output-compiler",
      "edge_type": "handoff",
      "label": "Compile Final Output"
    },
    {
      "source": "orchestrator",
      "target": "primary-producer",
      "edge_type": "handoff",
      "label": "Produce / Revise Deliverable"
    },
    {
      "source": "orchestrator",
      "target": "quality-auditor",
      "edge_type": "handoff",
      "label": "Audit Quality"
    },
    {
      "source": "orchestrator",
      "target": "reference-manager",
      "edge_type": "handoff",
      "label": "Manage References / Dependencies"
    },
    {
      "source": "orchestrator",
      "target": "repo-liaison",
      "edge_type": "handoff",
      "label": "Cross-Repository Liaison"
    },
    {
      "source": "orchestrator",
      "target": "security",
      "edge_type": "handoff",
      "label": "Security Review"
    },
    {
      "source": "orchestrator",
      "target": "technical-validator",
      "edge_type": "handoff",
      "label": "Validate Technical Accuracy"
    },
    {
      "source": "orchestrator",
      "target": "visual-designer",
      "edge_type": "handoff",
      "label": "Generate / Revise Diagram"
    },
    {
      "source": "orchestrator",
      "target": "work-summarizer",
      "edge_type": "handoff",
      "label": "Summarize Work Period"
    },
    {
      "source": "orchestrator",
      "target": "adversarial",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "agent-refactor",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "agent-updater",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "axiom-auditor",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "cleanup",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "code-hygiene",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "cohesion-repairer",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "conflict-auditor",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "conflict-resolution",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "counterexample-hunter",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "engine-advisor",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "evaluation-expert",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "fidelity-auditor",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "format-converter",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "git-operations",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "harness-spec-expert",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "interpretation-advisor",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "lean-informalization",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "lean-prover",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "logic-articulator",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "methods-review-expert",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "navigator",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "output-compiler",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "post-production-auditor",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "primary-producer",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "proof-dossiers-expert",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "proof-library-expert",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "proof-strategist",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "quality-auditor",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "reference-manager",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "repo-liaison",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "research-analyst",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "retrieval-integrator",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "security",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "statement-formalizer",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "tactic-planner",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "technical-validator",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "visual-designer",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "orchestrator",
      "target": "work-summarizer",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "statement-formalizer",
      "target": "adversarial",
      "edge_type": "handoff",
      "label": "Audit Hidden Hypotheses"
    },
    {
      "source": "statement-formalizer",
      "target": "interpretation-advisor",
      "edge_type": "handoff",
      "label": "Ask for Readings"
    },
    {
      "source": "statement-formalizer",
      "target": "orchestrator",
      "edge_type": "handoff",
      "label": "Return to Orchestrator for G-FID"
    },
    {
      "source": "statement-formalizer",
      "target": "adversarial",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "statement-formalizer",
      "target": "interpretation-advisor",
      "edge_type": "agents-list",
      "label": null
    },
    {
      "source": "statement-formalizer",
      "target": "orchestrator",
      "edge_type": "agents-list",
      "label": null
    }
  ],
  "adjacency": {
    "adversarial": [],
    "agent-refactor": [],
    "agent-updater": [],
    "axiom-auditor": [
      "lean-prover",
      "orchestrator",
      "statement-formalizer"
    ],
    "cleanup": [],
    "code-hygiene": [],
    "cohesion-repairer": [],
    "conflict-auditor": [],
    "conflict-resolution": [],
    "content-enricher": [],
    "counterexample-hunter": [
      "lean-prover",
      "orchestrator"
    ],
    "devops-bloat": [],
    "engine-advisor": [],
    "evaluation-expert": [],
    "fidelity-auditor": [],
    "format-converter": [],
    "git-operations": [],
    "harness-spec-expert": [],
    "interpretation-advisor": [],
    "lean-informalization": [],
    "lean-prover": [
      "counterexample-hunter",
      "orchestrator",
      "statement-formalizer",
      "tactic-planner"
    ],
    "logic-articulator": [],
    "methods-review-expert": [],
    "navigator": [],
    "orchestrator": [
      "adversarial",
      "agent-refactor",
      "agent-updater",
      "axiom-auditor",
      "cleanup",
      "code-hygiene",
      "cohesion-repairer",
      "conflict-auditor",
      "conflict-resolution",
      "counterexample-hunter",
      "engine-advisor",
      "evaluation-expert",
      "fidelity-auditor",
      "format-converter",
      "git-operations",
      "harness-spec-expert",
      "interpretation-advisor",
      "lean-informalization",
      "lean-prover",
      "logic-articulator",
      "methods-review-expert",
      "navigator",
      "output-compiler",
      "post-production-auditor",
      "primary-producer",
      "proof-dossiers-expert",
      "proof-library-expert",
      "proof-strategist",
      "quality-auditor",
      "reference-manager",
      "repo-liaison",
      "research-analyst",
      "retrieval-integrator",
      "security",
      "statement-formalizer",
      "tactic-planner",
      "technical-validator",
      "visual-designer",
      "work-summarizer"
    ],
    "output-compiler": [],
    "post-production-auditor": [],
    "pr-manager": [],
    "pr-notifier": [],
    "primary-producer": [],
    "proof-dossiers-expert": [],
    "proof-library-expert": [],
    "proof-strategist": [],
    "quality-auditor": [],
    "reference-manager": [],
    "repo-liaison": [],
    "research-analyst": [],
    "retrieval-integrator": [],
    "security": [],
    "statement-formalizer": [
      "adversarial",
      "interpretation-advisor",
      "orchestrator"
    ],
    "tactic-planner": [],
    "team-builder": [],
    "technical-validator": [],
    "visual-designer": [],
    "work-summarizer": []
  }
}
```
<!-- AGENTTEAMS:END content -->
