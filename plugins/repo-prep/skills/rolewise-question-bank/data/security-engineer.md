# Interview Question Bank: Security Engineer

**Role slug:** `security-engineer`
**Level:** Mid-level (3–8 years WEx)
**Generated:** 2026-04-30
**Version:** 1

---

## Base Concepts

Questions probing depth and reasoning in the role's core technical domain.

1. Walk me through how you'd conduct a threat model for a new API service. What's your methodology and what artifacts do you produce?
2. How do you think about the difference between authentication and authorization in a system design context? Where do systems typically get this wrong?
3. Walk me through how an SSRF attack works, what conditions enable it, and how you'd prevent it in an application you're building.
4. How do you approach secure code review — what are you looking for, and how do you prioritize findings?
5. Explain how JWT tokens work from a security perspective — what can go wrong with their implementation?
6. Walk me through how you'd design a secrets management strategy for a microservices architecture.
7. What's the difference between symmetric and asymmetric encryption in the context of practical application security?
8. Walk me through how SQL injection still happens in modern applications despite prepared statements and ORMs.
9. How do you think about the principle of least privilege in practice — what does applying it look like in a cloud environment?
10. Walk me through how you'd respond to a report of a suspected security incident in a production environment.
11. What's the difference between a vulnerability and an exploit? Walk me through how you communicate risk severity to engineering teams.
12. How do you approach dependency security management — what does your process look like for identifying and triaging vulnerable dependencies?
13. Walk me through how CORS works from a security perspective and what misconfiguration looks like.

---

## New Developments

Questions about recent paradigm shifts, tooling changes, and evolving practices.

1. How has AI changed the threat landscape for applications you're securing — what new attack surfaces has it created?
2. What's your threat model for an LLM-powered application — what's unique about prompt injection as an attack vector?
3. How do you think about supply chain security now that attacks like SolarWinds and XZ Utils have demonstrated what's possible?
4. What's your take on SBOM (Software Bill of Materials) and sigstore attestation — what problem does it actually solve in practice?
5. How has the shift to cloud-native infrastructure changed how you approach identity and access management?
6. What's changed about how you think about secrets detection and prevention with the rise of AI coding assistants that can accidentally leak secrets?
7. How do you approach security for infrastructure-as-code (Terraform, Pulumi) — what are the specific risks and tools?
8. What's your take on shift-left security — what does it actually mean to "shift security left" and what typically gets in the way?
9. How has the adoption of containers and Kubernetes changed your attack surface model vs. traditional VM deployments?
10. What's your opinion on security chaos engineering — intentionally breaking things to test security controls?
11. How do you think about AI-assisted vulnerability discovery and security testing — what are the capabilities and limitations?

---

## Applied / Scenario

Situational and design questions requiring concrete reasoning through tradeoffs.

1. You're joining a 50-person startup as their first security hire. What's your first 90 days — what do you assess and what do you ship?
2. A bug bounty researcher reports an SSRF vulnerability in your application. Walk me through your triage, remediation, and disclosure process.
3. Design the security architecture for a SaaS product that handles medical records and must meet HIPAA requirements.
4. Your CI/CD pipeline was compromised and a malicious package was injected into a build. Walk me through your incident response.
5. You need to implement authentication for a public API with both human users and machine-to-machine clients. What's your design?
6. A developer pushed credentials to a public GitHub repo. Walk me through your response in the first hour.
7. How would you design a penetration testing program for a company that has never done one before? What do you scope first?
8. Design a security monitoring and alerting strategy for a cloud-native application. What do you alert on and what do you log for forensics?
9. You need to make the case to engineering leadership for investing in security tooling. How do you frame the ROI?
10. A third-party vendor requests broad access to your production database for an integration. How do you negotiate the access scope?

---

## Failure Modes

Questions about common mistakes, anti-patterns, and what separates solid from sloppy.

1. Walk me through how "security theater" — processes that look secure but aren't — develops in engineering organizations. What causes it?
2. What's wrong with relying solely on a WAF for application security? What does it fail to catch?
3. Walk me through a common failure mode where developers implement "security by obscurity" and what breaks when it's discovered.
4. What are the failure modes of a security scanning tool with too many false positives — what happens to the team's behavior?
5. Walk me through how credential stuffing attacks work and why password complexity requirements alone don't stop them.
6. What's the most common mistake when implementing OAuth 2.0 — what do developers get wrong and what's the security impact?
7. Walk me through how an attacker can exploit a race condition in a security-critical code path. What's a concrete example?
8. What goes wrong when security reviews happen only at the end of the development lifecycle rather than throughout?
9. Walk me through how misconfigured S3 bucket permissions have caused data breaches — what's the typical sequence of mistakes?
10. What's wrong with rotating API keys by issuing a new key and then deprecating the old one without a forced migration?
11. Walk me through how a JWT implementation vulnerability (algorithm confusion, weak secret) can lead to authentication bypass.
