# Multi-Region Active/Active Network Design

Declarative Multi-Region Active/Active Network Design across global anycast edge (`anycast-global-edge`), cross-region peering (`cross-region-peering`), active/active data mesh (`active-active-data-mesh`), and quorum witness control (`quorum-witness-control`), featuring strict schema and region-count/topology validation, inter-region RTT and replication RPO SLA evaluation, packet-loss thresholds, quorum and split-brain checks, JSON/CSV/JUnit XML/TXT reporting, SHA-256 audit ledger chaining, Terraform modules, OPA Rego guardrails, and implementations across 6 programming languages (Python, Go, Rust, TypeScript, PowerShell, and Bash).

Built and tested on Python 3.11+ (3.12 in container).

## 1. Executive summary

Active/active multi-region architectures fail silently when cross-region RTT climbs, replication RPO lags behind recovery budgets, quorum degrades, or split-brain conditions appear across peers. This repository implements a deterministic active/active network control plane (`activemeshctl`) where every regional pair and topology expectation is declared as YAML under `regions/*.yaml`, validated against JSON Schema and topology/region bounds, evaluated for RTT, RPO, packet loss, quorum health, and split-brain absence, exported as provider JSONs, a unified CSV matrix, JUnit XML, and summary text, and chained into a tamper-evident SHA-256 ledger.

## 2. Business context

| Item | Statement |
| --- | --- |
| Problem | Unverified cross-region RTT and replication RPO SLAs, quorum/split-brain risks, and non-repeatable multi-region failover checks |
| Stakeholders | Cloud & network architects, SRE/platform teams, data/resilience engineers, CI/CD release owners |
| Drivers | Repeatable active/active specs in Git, explicit RTT/RPO/loss SLAs, quorum & split-brain gates, JUnit + SHA-256 auditability |
| Constraints | Full validation, evaluation, compilation, doctor checks, and unit/benchmark tests execute offline with zero cloud credentials |
| Validation scope | Schema & topology/region validation, RTT/RPO/loss SLA checks, quorum & split-brain checks, JUnit/CSV/TXT/JSON compilation, ledger tamper detection, and unit tests |

## 3. Architecture at a glance

### 1. Active/Active Regional Pair RTT vs RPO SLA Margin

```mermaid
quadrantChart
    title Active/Active Regional Pair RTT vs RPO SLA Margin
    x-axis Low Replication RPO Lag --> High Replication RPO Lag
    y-axis Tight RTT Budget --> Relaxed RTT Budget
    quadrant-1 Low-Latency Strict-RPO
    quadrant-2 Low-Latency Relaxed-RPO
    quadrant-3 High-Latency Strict-RPO
    quadrant-4 High-Latency Relaxed-RPO
    EU-West-to-EU-Central: [0.22, 0.84]
    US-East-to-US-West: [0.30, 0.72]
    US-East-to-EU-West: [0.34, 0.62]
    Quorum-Five-Arbiter: [0.26, 0.68]
    AP-to-US-West-Edge: [0.42, 0.45]
```

### 2. Multi-Region Active/Active Release & Ledger GitFlow

```mermaid
gitGraph
    commit id: "init-active-active-specs"
    branch region-mesh-tuning
    checkout region-mesh-tuning
    commit id: "add-anycast-and-peering-yaml"
    commit id: "enforce-rpo-and-quorum-gates"
    checkout main
    merge region-mesh-tuning id: "release-v2-mesh-ledger"
    commit id: "chain-sha256-audit-evidence"
```

### 3. Declarative Spec to Artifact Flow

```mermaid
sankey-beta
    Declarative YAML Specs,activemeshctl Validator,12
    activemeshctl Validator,RTT & RPO SLA Evaluator,12
    RTT & RPO SLA Evaluator,Provider JSON & CSV Matrix,12
    RTT & RPO SLA Evaluator,JUnit XML & Summary TXT,12
    RTT & RPO SLA Evaluator,SHA-256 Audit Ledger,12
```

### 4. Active/Active Regional Suites by Provider

```mermaid
pie showData
    title Active/Active Regional Suites by Provider (12 Total)
    "anycast-global-edge" : 3
    "cross-region-peering" : 3
    "active-active-data-mesh" : 3
    "quorum-witness-control" : 3
```

### 5. Core Domain Entities & Ledger Relationships

```mermaid
erDiagram
    REGION_SPEC ||--|| SLA_EVALUATION : validates
    SLA_EVALUATION ||--|| PROVIDER_ARTIFACT : emits
    SLA_EVALUATION ||--|| LEDGER_ENTRY : chains
    REGION_SPEC {
        string region_id
        string topology
        int active_regions
    }
    SLA_EVALUATION {
        float simulated_rtt_ms
        float simulated_rpo_ms
        string status
    }
    LEDGER_ENTRY {
        int seq
        string prev_hash
        string entry_hash
    }
```

All 45 unique Mermaid diagrams (5 core views above plus 40 specialized diagrams) are stored under `diagrams/` (`diagrams/anycast-and-traffic-steering/`, `diagrams/cross-region-replication-mesh/`, `diagrams/split-brain-and-quorum-guards/`, `diagrams/telemetry-and-audit-ledger/`, and `diagrams/failover-and-gameday-flows/`).

## 4. Key design decisions

| Decision | Choice | Rejected alternative |
| --- | --- | --- |
| Declarative YAML region specs | Store regional expectations in `regions/*.yaml` with strict schema & topology checks | Ad-hoc scripts or spreadsheets without SLA or quorum bounds |
| RTT, RPO & loss SLA gates | Fail specs when RTT, RPO, or packet loss exceeds configured limits | Ignoring replication lag or latency drift during active/active checks |
| Quorum & split-brain gates | Fail specs when `quorum_healthy` is `false` or `split_brain_detected` is `true` | Assuming multi-region traffic is safe without quorum/split-brain checks |
| Multi-format reporting + SHA-256 ledger | Export provider JSONs, CSV matrix, JUnit XML, summary TXT, and a chained SHA-256 ledger | Console-only output without CI XML or tamper evidence |

## 5. Scope

- In scope: YAML active/active region parsing, schema and region-count (`2..16`) / topology / SLA validation, RTT/RPO/loss and quorum/split-brain evaluation, provider JSON / CSV / JUnit XML / summary TXT compilation, SHA-256 ledger chaining and tamper verification, 5 Terraform modules + stack, OPA Rego guardrails, GitHub Actions CI workflow, 6 programming languages, 45 Mermaid diagram files under `diagrams/`, and 54 Markdown documents under `docs/`.
- Out of scope: live cloud traffic steering mutations, production database failover execution, or external telemetry ingestion.

## 6. Technology stack (6 programming languages)

| Language / Component | Location | Responsibility |
| --- | --- | --- |
| Python 3.11+ | `src/activemeshctl/`, `ledger/`, `scripts/`, `tests/` | Core CLI (`validate`, `run`, `compile`), RTT/RPO/loss/quorum/split-brain evaluator, JUnit/CSV/TXT/JSON exporter, SHA-256 ledger, and unit/benchmark tests |
| Go | `src/go_anycast_probe/anycast_probe.go` | Regional RTT SLA budget evaluator |
| Rust | `src/rust_rtt_matrix/rtt_matrix.rs` | Inter-region RTT SLA headroom calculator in milliseconds |
| TypeScript | `src/ts_quorum_sim/quorum_sim.ts` | RTT and RPO SLA headroom and compliance simulator |
| PowerShell | `scripts/verify_mesh_windows.ps1` | Automated Windows validation, run, compile, doctor, and unit test runner |
| Bash | `scripts/run_polyglot_mesh.sh` | POSIX verification runner across Python and optional Go/Rust/Node toolchains |

## 7. Quick start (zero cloud accounts or live APIs needed)

```bash
git clone https://github.com/Adamson-lab/multi-region-active-active-network && cd multi-region-active-active-network
PYTHONPATH=src python3 -m activemeshctl.cli validate
PYTHONPATH=src python3 -m activemeshctl.cli run
PYTHONPATH=src python3 -m activemeshctl.cli compile
python3 scripts/doctor.py
python3 -m unittest discover -s tests -p "test_*.py" -v
```

## 8. Repository map

| Path | Content |
| --- | --- |
| `regions/` | 12 declarative YAML active/active region specs across anycast edge, peering, data mesh, and quorum control |
| `src/activemeshctl/` | Python CLI (`cli.py`) and RTT/RPO/loss/quorum/split-brain evaluator (`evaluator.py`) |
| `src/go_anycast_probe/`, `src/rust_rtt_matrix/`, `src/ts_quorum_sim/` | Go, Rust, and TypeScript regional RTT, headroom, and SLA modules |
| `ledger/` | Tamper-evident SHA-256 hash chain (`MeshAuditLedger`) |
| `generated/` | Provider-grouped JSON region results plus `unified-reports/` (`active-active-matrix.csv`, `active-active-junit.xml`, `active-active-summary.txt`, `active-active-audit-ledger.json`) |
| `infra/modules/`, `infra/stacks/` | 5 Terraform modules (`anycast-steering-controller`, `cross-region-mesh-link`, `quorum-witness-node`, `active-active-telemetry-sink`, `mesh-evidence-vault`) and active/active stack |
| `policies/`, `schema/`, `config/`, `templates/` | OPA Rego guardrails, JSON Schema, system defaults, and JUnit template |
| `scripts/`, `.github/workflows/` | Doctor preflight, evidence collector, Windows PowerShell & Bash runners, and GitHub Actions CI |
| `diagrams/`, `docs/` | 45 unique Mermaid `.mmd` diagrams across 5 subdirectories and 54 docs across 9 subdirectories |
| `tests/`, `benchmarks/` | Unit, SLA/quorum/split-brain failure, ledger tamper, and benchmark tests |

## 9. Validation status

| Check | Status | Notes |
| --- | --- | --- |
| Schema, topology/region bounds & active/active spec validation | Tested | Verified via `PYTHONPATH=src python3 -m activemeshctl.cli validate` and `tests/test_activemeshctl.py` |
| RTT, RPO, loss, quorum & split-brain evaluation + JUnit/CSV/TXT/JSON export | Tested | Verified via `PYTHONPATH=src python3 -m activemeshctl.cli compile` |
| SHA-256 audit ledger tamper detection | Tested | Verified via `tests/test_activemeshctl.py` |
| Live `terraform validate` / `opa eval` | Not run here | Requires optional `terraform` and `opa` binaries |

## 10. License

MIT — see `LICENSE`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, and `SECURITY.md`. Contact: `favouradamson803@gmail.com`.

## 11. Active/Active Providers

- `anycast-global-edge`: Global anycast BGP steering and regional edge health verification.
- `cross-region-peering`: Full-mesh and hub-spoke inter-region connectivity and latency budgets.
- `active-active-data-mesh`: Multi-primary cross-region replication freshness (`max_rpo_ms`) and write proxy checks.
- `quorum-witness-control`: Multi-region arbiter quorum (`quorum_healthy`) and split-brain prevention (`split_brain_detected`).

## 12. Supported Topologies & Environments

- Topologies: `ACTIVE_ACTIVE_MESH`, `ANYCAST_RING`, `WITNESS_QUORUM`, and `CROSS_REGION_HUB`.
- Environments: `prod`, `staging`, `dev`, `shared-services`, and `global-edge`.
- Active region count bounds: `2` to `16` active regions per specification.

## 13. Declarative Region Specification Schema (`schema/active_active_region.schema.json`)

- Enforces 16 required keys (`region_id`, `provider`, `environment`, `topology`, `primary_region`, `peer_region`, `active_regions`, `max_rtt_ms`, `simulated_rtt_ms`, `max_rpo_ms`, `simulated_rpo_ms`, `max_loss_pct`, `simulated_loss_pct`, `quorum_healthy`, `split_brain_detected`, `owner_team`) with `additionalProperties: false`.
- Rejects duplicate `region_id` entries, invalid enum values, non-boolean flags, or out-of-range numeric thresholds.

## 14. RTT, RPO & Packet Loss SLA Evaluation

- `rtt_within_sla`: True when `simulated_rtt_ms <= max_rtt_ms`.
- `rpo_within_sla`: True when `simulated_rpo_ms <= max_rpo_ms`.
- `loss_within_sla`: True when `simulated_loss_pct <= max_loss_pct`.
- Any SLA breach records a clear explanation in `failure_reasons` and sets `status` to `FAIL`.

## 15. Quorum & Split-Brain Guardrails

- Requires `quorum_healthy == true` and `split_brain_detected == false` for a passing active/active evaluation.
- Automatically tags compliant meshes with `split_brain_free`, `rtt_rpo_loss_sla_compliant`, `prod_active_mesh` / `nonprod_active_mesh`, and `multi_region_quorum_4plus` / `regional_pair_or_triad`.

## 16. Compiled Artifacts & Reports (`generated/`)

- Per-provider JSON files written under `generated/<provider>/<region_id>.json` with deterministic sorted keys.
- Unified CSV matrix at `generated/unified-reports/active-active-matrix.csv`.
- CI test report at `generated/unified-reports/active-active-junit.xml`.
- Human-readable summary at `generated/unified-reports/active-active-summary.txt`.
- Audit ledger report at `generated/unified-reports/active-active-audit-ledger.json`.

## 17. SHA-256 Tamper-Evident Audit Ledger (`ledger/mesh_chain.py`)

- Each ledger entry hashes `seq|prev_hash|operation|region_id|payload_json` using SHA-256, starting from `0` * 64 for sequence `1`.
- `MeshAuditLedger.verify()` validates sequential numbering, previous hash chaining, and payload digests, returning `(False, ...)` if any entry is modified.

## 18. Terraform Modules & Enterprise Stack (`infra/`)

- `infra/modules/anycast-steering-controller`: Configures global anycast steering pools (`2..16` active regions).
- `infra/modules/cross-region-mesh-link`: Models inter-region peering mesh links and RTT SLA ceilings.
- `infra/modules/quorum-witness-node`: Configures arbiter witness groups with split-brain fencing enabled.
- `infra/modules/active-active-telemetry-sink`: Configures RPO budget thresholds and streaming telemetry flags.
- `infra/modules/mesh-evidence-vault`: Enforces immutable retention (`retention_days >= 90`, default `365`).
- `infra/stacks/multi-region-active-active-suite/main.tf`: Composes all 5 modules into a unified topology output.

## 19. OPA Rego Policy Guardrails (`policies/active_active_guardrails.rego`)

- Defines `allow_region_spec` in `package mesh.active_active` to verify provider, topology, active region count (`2..16`), SLA bounds, and boolean quorum/split-brain fields.

## 20. Polyglot Companion Modules (`src/go_anycast_probe`, `src/rust_rtt_matrix`, `src/ts_quorum_sim`)

- Go (`anycast_probe.go`): Evaluates primary/peer region RTT against `max_rtt_ms`.
- Rust (`rtt_matrix.rs`): Computes RTT budget headroom (`budget_ms - observed_ms`) for a region pair.
- TypeScript (`quorum_sim.ts`): Computes RTT headroom, RPO headroom, and SLA compliance across region specs.

## 21. Operational & Forensic Scripts (`scripts/`)

- `scripts/doctor.py`: Verifies `config/mesh_defaults.json`, `schema/active_active_region.schema.json`, and `regions/*.yaml`.
- `scripts/collect_evidence.py`: Runs validation, artifact compilation, and unit tests, saving `evidence/latest-mesh-run.json`.
- `scripts/verify_mesh_windows.ps1`: Runs the full Python verification suite on Windows PowerShell.
- `scripts/run_polyglot_mesh.sh`: Runs Python checks plus optional Go, Rust, and Node checks on POSIX shells.

## 22. GitHub Actions CI/CD Workflow (`.github/workflows/active-active-mesh-ci.yml`)

- Triggers on pushes to `main` and pull requests with least-privilege `contents: read` permissions.
- Runs `scripts/doctor.py`, `activemeshctl.cli validate`, `activemeshctl.cli compile`, and `unittest discover`.

## 23. Documentation Suite (`docs/` — 54 Files Across 9 Directories)

- Organized across `01-architecture`, `02-adr`, `03-operations`, `04-security`, `05-active-active-topologies`, `06-latency-rpo-and-quorum-gates`, `07-forensics-and-polyglot-tools`, `08-testing-and-benchmarks`, and `09-compliance-and-gamedays` (6 guides per directory).

## 24. Diagram Suite (`diagrams/` — 45 Files Across 5 Directories)

- Organized across `anycast-and-traffic-steering`, `cross-region-replication-mesh`, `split-brain-and-quorum-guards`, `telemetry-and-audit-ledger`, and `failover-and-gameday-flows` (each `README.md` diagram is also saved as a `.mmd` file).

## 25. Testing & Performance Benchmarks (`tests/test_activemeshctl.py`)

- Covers positive/negative validation, RTT/RPO/loss SLA checks, quorum/split-brain checks, artifact compilation, SHA-256 ledger tamper detection, and 1,000-iteration evaluation throughput benchmarks.
