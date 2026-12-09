# Eduardo González

[![Website](https://img.shields.io/badge/website-edggdev.cloud-111111?style=flat-square&labelColor=0a0a0a)](https://edggdev.cloud)
[![Salda](https://img.shields.io/badge/salda-live_demo-f54900?style=flat-square&labelColor=0a0a0a)](https://salda.edggdev.cloud)
[![Hackathon México 2026](https://img.shields.io/badge/hackathon-México_2026-2563eb?style=flat-square&labelColor=0a0a0a)](https://github.com/edgonzalezg/salda)
[![Location](https://img.shields.io/badge/based_in-Mexico_City-6b7280?style=flat-square&labelColor=0a0a0a)](https://github.com/edgonzalezg)

> Senior software engineer. I design and ship end-to-end systems — APIs, data models, web clients, and developer tooling — with an emphasis on clear boundaries and operational discipline.

---

## Featured · Hackathon México 2026

### [Salda](https://github.com/edgonzalezg/salda)

Split a bill, settle the net, and collect payment over **CoDi** through [pey](https://pey.build). Live rooms, QR, push notifications, and payment links — no card-terminal fees and no fund custody.

| | |
| :--- | :--- |
| **Repository** | [edgonzalezg/salda](https://github.com/edgonzalezg/salda) |
| **Demo** | [salda.edggdev.cloud](https://salda.edggdev.cloud) |
| **Domain** | Real-time payments · CoDi · Mexico |
| **Role** | Product, architecture, and implementation |

```mermaid
flowchart LR
  A[Merchant / host] --> B[Salda]
  B --> C[Live room]
  C --> D[QR · Push · Link]
  D --> E[pey]
  E --> F[CoDi]
  F --> G[Settlement]
```

<details>
<summary><strong>Stack snapshot</strong></summary>

<br>

- **Web** — Astro SSR, feature-based UI
- **API** — FastAPI, hexagonal / clean architecture
- **Realtime** — NATS JetStream
- **Edge** — Envoy gateway · Openship deploy · custom domain

</details>

---

## Focus

1. **Backend platforms** — hexagonal services, explicit ports, reversible migrations
2. **Developer tooling** — CLIs, TUIs, reproducible local and remote workspaces
3. **Typed product surfaces** — full-stack TypeScript with a shared data contract
4. **Operational clarity** — health checks, edge error pages, deploy hygiene

## Stack

```text
Languages   TypeScript · Go · Python · C# · C++
Runtime     Node.js · NestJS · Next.js · React · Astro
Data        Prisma · SQL · NATS
Delivery    Docker · Kubernetes · Terraform · CI
```

## Elsewhere

| Surface | Link |
| :--- | :--- |
| Website | [edggdev.cloud](https://edggdev.cloud) |
| Salda demo | [salda.edggdev.cloud](https://salda.edggdev.cloud) |
| Hackathon entry | [edgonzalezg/salda](https://github.com/edgonzalezg/salda) |

---

## Profile pulse

<!-- pulse:start -->
```text
┌─ profile pulse ──────────────────────────────────────┐
│  target   salda.edggdev.cloud                         │
│  status   online    signal ##########              │
│  detail   {"status":"ok"}                            │
│  clock    2026-12-09 00:21 CST                       │
│  note     Ship the demo path first; polish rides alo │
└──────────────────────────────────────────────────────┘
```

![Profile pulse](./assets/pulse.svg)
<!-- pulse:end -->

<sub>Refreshed by [`.github/workflows/profile-pulse.yml`](./.github/workflows/profile-pulse.yml) — live health probe and generated SVG. No secrets required.</sub>
