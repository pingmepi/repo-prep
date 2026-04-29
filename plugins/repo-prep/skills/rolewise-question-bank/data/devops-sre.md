# Interview Question Bank: DevOps / Platform / SRE

**Role slug:** `devops-sre`
**Level:** Mid-level (3–8 years WEx)
**Generated:** 2026-04-30
**Version:** 1

---

## Base Concepts

Questions probing depth and reasoning in the role's core technical domain.

1. Walk me through how you'd design a zero-downtime deployment strategy for a stateful service. What are the failure points?
2. What's the difference between an SLO, SLA, and SLI? Walk me through how you'd define them for a specific service.
3. How do you think about alert thresholds — what's wrong with alerting on every anomaly, and how do you design alerts that are actionable?
4. Walk me through how Kubernetes handles a pod failure — what's the sequence of events and what controls behavior at each step?
5. What's the difference between horizontal pod autoscaling and vertical pod autoscaling? When is each appropriate?
6. How do you approach secrets management in a containerized environment — what's the risk of baking secrets into images?
7. Walk me through how you'd design a CI/CD pipeline for a service with multiple environments (dev → staging → prod).
8. What's the difference between a blue/green deployment and a canary deployment? When would you choose each?
9. How do you approach Kubernetes resource requests vs. limits? What happens when you get them wrong?
10. Walk me through how a distributed tracing system works — what instrumentation is required and what can you diagnose with it that you can't diagnose with logs alone?
11. What's the difference between persistent volumes and ephemeral storage in Kubernetes? What breaks when you confuse them?
12. How do you approach on-call rotations and runbooks — what makes an on-call experience sustainable vs. exhausting?
13. Walk me through how you'd implement a rollback strategy for an infrastructure change managed with Terraform.
14. What's the difference between observability and monitoring? Why does the distinction matter in practice?

---

## New Developments

Questions about recent paradigm shifts, tooling changes, and evolving practices.

1. What's your take on the platform engineering movement — how is it different from traditional DevOps, and what problem does it actually solve?
2. How has eBPF changed what's possible in observability and network policy enforcement at the kernel level?
3. What's your opinion on GitOps (ArgoCD, Flux) vs. push-based CI/CD for Kubernetes deployments? When does each break down?
4. How do you think about FinOps practices in a cloud environment — what does "shift left" mean for cost awareness?
5. What's changed about how you think about container security now that supply chain attacks (like Log4Shell, XZ Utils) have become more common?
6. How has the emergence of service meshes (Istio, Linkerd) changed what you need to implement at the application layer vs. the infrastructure layer?
7. What's your take on Internal Developer Portals (Backstage and similar) — what problem do they actually solve and when is the overhead worth it?
8. How has AI-assisted incident response (AIOps) changed your on-call workflow in practice — what's useful vs. hype?
9. What's your opinion on infrastructure testing (Terratest, Pulumi's testing framework) — is it worth the investment?
10. How has the shift from VMs to containers to serverless changed how you think about cold start and resource allocation?
11. What's changed about how you approach multi-cloud or cloud-agnostic infrastructure — when is the abstraction cost worth it?
12. How do you think about SBOM (Software Bill of Materials) and supply chain attestation in your build pipeline?

---

## Applied / Scenario

Situational and design questions requiring concrete reasoning through tradeoffs.

1. A critical service is experiencing intermittent latency spikes in production. You have logs, metrics, and traces. Walk me through your debugging methodology.
2. Design a CI/CD system for a company with 50 engineers shipping to production 10x daily. What are the components and what are the reliability requirements on the pipeline itself?
3. Your Kubernetes cluster is using 90% of its node capacity. Walk me through your capacity planning and scaling approach.
4. You need to migrate a stateful legacy application from bare metal to Kubernetes. What are the phases and what are the risks at each step?
5. An on-call alert fires at 2am for a database CPU spike. Walk me through your first 10 minutes of incident response.
6. Design a disaster recovery strategy for a production system with an RTO of 1 hour and RPO of 15 minutes.
7. Your infrastructure costs doubled last quarter. Walk me through your investigation and optimization approach.
8. A production deploy went wrong and you need to roll back. Walk me through the sequence of decisions and actions.
9. Design a secrets rotation system for a set of microservices that use database credentials and API keys.
10. Your team is adopting Terraform for the first time. Walk me through how you'd structure the codebase and manage state.

---

## Failure Modes

Questions about common mistakes, anti-patterns, and what separates solid from sloppy.

1. Walk me through the failure mode that happens when Kubernetes resource limits are set too low — what does the operator see and how do you fix it?
2. What's wrong with storing Terraform state locally? What incidents have you seen or heard about from this pattern?
3. Walk me through how alert fatigue develops in a team, what causes it, and how you fix the culture and tooling.
4. What are the most common Kubernetes networking misconfigurations that cause intermittent failures?
5. What goes wrong when you don't implement proper health checks (liveness vs. readiness) for a service in Kubernetes?
6. Walk me through a scenario where a misconfigured log aggregation pipeline caused an incident to be missed or diagnosed late.
7. What's wrong with having no runbooks — and what's wrong with having runbooks that nobody reads or updates?
8. Walk me through how a cascading failure typically starts in a distributed system. What circuit breaker patterns prevent it?
9. What are the failure modes when you scale a stateful service horizontally without sticky sessions or session replication?
10. What's the danger of `kubectl apply` in production without a change management process?
11. Walk me through how a misconfigured autoscaler caused an incident — what's the specific failure mode?
