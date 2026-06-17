# Section 9: Architecture and System Design

Model answers for Amazon/AWS-style cloud and DevOps system design interviews, accurate as of 2026.

**A good framework for any design question:** (1) **Clarify requirements** — scale, latency, consistency, budget, compliance, read/write mix; (2) **Sketch the components** — entry point, compute, data, async glue; (3) **Address the cross-cutting concerns** — availability (multi-AZ/region), security (IAM, encryption, network isolation), scaling (horizontal + managed services), and cost; (4) **State trade-offs** explicitly — interviewers care more about *why* you chose something than the choice itself. Lead with the simplest design that meets the requirements, then layer in complexity only where justified.

### 1. Design a simple highly available web application on AWS.

- **Requirements:** serve web traffic with no single point of failure, survive instance/AZ loss, scale with demand.
- **Components:** Route 53 for DNS → Application Load Balancer (ALB) spanning multiple AZs → an Auto Scaling Group (ASG) of EC2 (or ECS/Fargate) across at least two AZs → a Multi-AZ RDS instance for state.
- **HA:** ALB and ASG both span 2+ AZs; RDS Multi-AZ provides automatic failover to a standby. Health checks remove unhealthy targets automatically.
- **Scaling:** ASG target-tracking policy on CPU or ALB request count; scale out under load, in when idle.
- **Security:** ALB in public subnets, EC2/RDS in private subnets; security groups restrict RDS to the app tier only; TLS terminated at the ALB via ACM.
- **Trade-off:** EC2 gives control but more ops; Fargate or even a fully managed PaaS reduces operational burden at higher per-unit cost. Start managed unless there's a reason not to.

### 2. Design a secure three-tier architecture on AWS.

- **Requirements:** clear separation of web, application, and data tiers with least-privilege networking.
- **Components:** **Web tier** — ALB + web servers in public subnets (or ALB public, servers private). **App tier** — EC2/ECS in private subnets behind an internal load balancer. **Data tier** — RDS/Aurora in isolated private subnets with no internet route.
- **Network:** one VPC, public + private subnets per AZ; NAT Gateway for outbound from private subnets; data subnets have no NAT (most locked down).
- **Security:** security groups chained tier-to-tier (web SG → app SG → db SG), so each tier only accepts traffic from the tier above; secrets in Secrets Manager; encryption at rest (KMS) and in transit (TLS).
- **HA:** every tier spans 2+ AZs; Aurora or RDS Multi-AZ for the database.
- **Trade-off:** more subnets/SGs means more to manage, but the blast radius of a compromise is contained. WAF on the ALB adds L7 protection.

### 3. Design an architecture for a static website.

- **Requirements:** serve HTML/CSS/JS/images with low latency globally, cheaply, and with no servers to manage.
- **Components:** **S3 bucket** holds the static assets → **CloudFront** CDN in front for global edge caching → **Route 53** for the custom domain → **ACM** for the TLS certificate.
- **Security:** keep the bucket private and grant access only to CloudFront via Origin Access Control (OAC); never make the bucket public. Add a WAF on CloudFront if needed.
- **Performance/Cost:** CloudFront caches at edge locations, cutting latency and S3 request costs; this is effectively serverless and scales to any traffic with near-zero idle cost.
- **Dynamic bits:** if you need light backend logic (forms, auth), add API Gateway + Lambda, or Lambda@Edge / CloudFront Functions for header rewrites and redirects.
- **Trade-off:** invalidating the CloudFront cache on deploys costs a small amount and adds latency; versioned object names (cache-busting) are usually preferable to wholesale invalidations.

### 4. Design an architecture for a containerised application.

- **Requirements:** run containers reliably, scale them, and manage images and deployments.
- **Components:** **ECR** for the image registry → **ECS on Fargate** (serverless containers) or **EKS** (Kubernetes) for orchestration → ALB to route traffic to tasks/pods → RDS/Aurora or DynamoDB for state.
- **HA & scaling:** run tasks across multiple AZs; ECS Service Auto Scaling (or Kubernetes HPA + Cluster Autoscaler/Karpenter on EKS) scales on CPU/memory/custom metrics; ALB health checks replace failed containers.
- **Security:** task/pod IAM roles (IRSA on EKS) for least-privilege access; images scanned in ECR; secrets injected from Secrets Manager/SSM; containers in private subnets.
- **CI/CD:** build image → push to ECR → CodePipeline/CodeDeploy (or GitOps) does rolling or blue/green deploys.
- **Trade-off:** **Fargate** removes node management and is great for most workloads; **EKS** offers richer ecosystem and portability but adds operational complexity. Choose Fargate unless you need Kubernetes-specific features or multi-cloud portability.

### 5. Design an architecture that survives one Availability Zone failure.

- **Requirements:** the application keeps serving if any single AZ goes down, with no manual intervention.
- **Approach:** deploy redundant capacity across **at least two (ideally three) AZs** so that losing one still leaves enough capacity to serve full load.
- **Components:** ALB spanning all chosen AZs; ASG/ECS with instances/tasks distributed across AZs; RDS Multi-AZ or Aurora (which keeps replicas in multiple AZs and fails over automatically); data on S3/DynamoDB which are already multi-AZ by design.
- **Key sizing decision:** provision for N+1 — if you need capacity X and run across 3 AZs, each AZ should hold enough that two AZs cover X. Don't run "just enough" in two AZs or an AZ loss halves capacity.
- **Stateless app tier** makes failover trivial; push session/state to DynamoDB or ElastiCache (multi-AZ).
- **Trade-off:** spreading across more AZs costs more idle capacity but is the cheapest insurance against the most common real-world failure. Cross-AZ data transfer adds minor cost.

### 6. Design a private application that only employees can access.

- **Requirements:** internal-only access, no public exposure, authenticated to corporate identity.
- **Network options:** host behind an **internal ALB** in private subnets; reach it via **VPN (Client VPN / Site-to-Site)** or **AWS Direct Connect** from the corporate network. No public IPs, no internet-facing endpoints.
- **Zero-trust alternative:** put the app behind an identity-aware proxy (e.g. Verified Access) so each request is authenticated/authorized against IdP signals without a full VPN tunnel.
- **Identity:** integrate with the corporate IdP via SSO (IAM Identity Center / SAML / OIDC); enforce MFA.
- **Security:** security groups and NACLs restrict source ranges to VPN/corporate CIDRs; WAF for extra filtering; all traffic over TLS; CloudTrail + access logs for audit.
- **Trade-off:** VPN is simple and well-understood but is coarse-grained (network-level); Verified Access / zero-trust gives per-request, per-user control at the cost of more setup. For a small employee base, an internal ALB + VPN is often enough.

### 7. Design a system where users upload files and the backend processes them asynchronously.

- **Requirements:** accept uploads, decouple upload from processing, handle bursts and failures without losing work.
- **Flow:** client requests a **pre-signed S3 URL** and uploads directly to S3 (offloads bandwidth from the app). S3 emits an **event** → **SQS queue** (or EventBridge) → **Lambda or ECS workers** consume and process → results written to S3/DynamoDB; user notified.
- **Why a queue:** decouples ingestion from processing so spikes are buffered; workers scale independently of upload rate.
- **Reliability:** SQS retries on failure; a **dead-letter queue** captures messages that fail repeatedly for inspection; processing should be **idempotent** since at-least-once delivery can re-deliver.
- **Scaling:** Lambda scales automatically with queue depth; for long/heavy jobs use ECS/Fargate or Step Functions to orchestrate multi-stage pipelines.
- **Security:** pre-signed URLs are short-lived and scoped; S3 encryption (KMS); worker IAM roles least-privilege.
- **Trade-off:** Lambda is simplest but has time/memory limits (long-running or GPU work needs containers/Batch). Direct-to-S3 upload is more efficient than proxying bytes through the app.

### 8. Design a system that sends emails after a user signs up.

- **Requirements:** reliably send a welcome/verification email without blocking the signup request.
- **Flow:** signup handler writes the user, then **publishes an event** (EventBridge or SNS) rather than sending email inline. A subscriber (**Lambda**) consumes the event and sends via **Amazon SES**.
- **Why async:** sending email synchronously would couple signup latency/availability to the email provider — decoupling keeps signup fast and resilient.
- **Reliability:** SNS/EventBridge retries; a DLQ catches failures; idempotency (e.g. dedupe on user ID + event type) prevents duplicate sends on retry.
- **Deliverability/Security:** verify the sending domain in SES with **SPF, DKIM, and DMARC**; request production access (out of sandbox); handle bounces/complaints via SNS to protect sender reputation.
- **Scaling:** SES + Lambda scale automatically; for high volume use configuration sets and dedicated IPs.
- **Trade-off:** EventBridge gives richer routing/filtering and fan-out to multiple consumers; a plain SQS+Lambda is simpler if you only ever need one consumer.

### 9. Design a system that handles sudden traffic spikes.

- **Requirements:** absorb large, unpredictable bursts without dropping requests or over-provisioning for the average.
- **Strategies — buffer, cache, and scale:**
  - **Buffer writes:** put a queue (SQS/Kinesis) between the front door and the workers so spikes are absorbed and drained at a sustainable rate.
  - **Cache reads:** CloudFront/CDN at the edge and ElastiCache (Redis) for hot data to keep load off the origin and database.
  - **Scale compute:** serverless (Lambda, Fargate) or ASG with aggressive target-tracking; pre-warm/provisioned concurrency for known events (sales, launches).
- **Protect the system:** API Gateway throttling/usage plans and WAF rate limiting to shed abusive or runaway traffic gracefully (return 429 rather than fall over).
- **Data tier:** DynamoDB on-demand (or auto-scaling) handles spiky workloads without capacity planning; read replicas for RDS-backed reads.
- **Trade-off:** queuing adds latency and means eventual rather than immediate processing — acceptable for writes that don't need a synchronous result. Provisioned concurrency removes cold-start latency but costs even when idle.

### 10. Design a system that stores sensitive customer data securely.

- **Requirements:** protect PII/financial data, enforce least privilege, support compliance and auditability.
- **Encryption:** at rest with **KMS** (customer-managed keys, rotation enabled) across S3, RDS/Aurora, DynamoDB, EBS; in transit with TLS everywhere. Consider field-level/client-side encryption for the most sensitive fields.
- **Access control:** least-privilege **IAM** roles and policies; no shared credentials; secrets in **Secrets Manager** with rotation; scope KMS key policies tightly.
- **Network isolation:** data stores in private subnets, no public access; VPC endpoints so traffic to S3/DynamoDB stays on the AWS network; security groups restrict to the app tier.
- **Auditing & detection:** CloudTrail for all API calls, S3/DB access logs, GuardDuty for threat detection, Macie to discover/classify PII in S3, Config rules to catch drift.
- **Data lifecycle:** retention/deletion policies, tokenization or masking in non-prod, backups encrypted and access-controlled.
- **Trade-off:** customer-managed KMS keys and field-level encryption add operational and latency overhead but give stronger control and clearer compliance posture than default keys.

### 11. How would you reduce cost in an AWS environment?

- **Start with visibility:** use Cost Explorer, the Cost and Usage Report, and Budgets/anomaly detection to find where money actually goes before optimizing.
- **Right-size:** match instance types/sizes to real utilization (Compute Optimizer); kill idle/zombie resources (unattached EBS, idle load balancers, old snapshots).
- **Pricing models:** **Savings Plans / Reserved Instances** for steady baseline workloads; **Spot** for fault-tolerant/batch compute; on-demand only for spiky/unpredictable load.
- **Go serverless/managed** where it fits — Lambda/Fargate/DynamoDB on-demand mean you pay only for use and eliminate idle capacity.
- **Storage tiering:** S3 lifecycle policies to Infrequent Access/Glacier; S3 Intelligent-Tiering for unknown access patterns.
- **Reduce data transfer:** CloudFront and VPC endpoints cut egress and cross-AZ costs.
- **Trade-off:** commitments (RIs/Savings Plans) trade flexibility for discount, and Spot trades reliability for price — apply each only where the workload's characteristics match.

### 12. How would you improve reliability in an AWS environment?

- **Eliminate single points of failure:** multi-AZ for every tier (and multi-region for critical workloads); redundant, stateless compute behind load balancers.
- **Health checks & self-healing:** ALB health checks + ASG/ECS replacement of unhealthy instances; Route 53 health checks for DNS failover.
- **Decouple & degrade gracefully:** queues (SQS) to absorb downstream failures; retries with exponential backoff and jitter; circuit breakers and timeouts; idempotent operations.
- **Backups & DR:** automated backups, point-in-time recovery, tested restores; define RTO/RPO and pick a DR strategy (backup-restore → pilot light → warm standby → active-active) to match.
- **Data durability:** managed stores (S3 11 nines, DynamoDB, Aurora) over self-managed where possible.
- **Practice failure:** game days / chaos testing, and monitor with CloudWatch alarms so issues are caught early.
- **Trade-off:** higher reliability (multi-region active-active) costs significantly more and adds complexity — size the investment to the business impact of downtime.

### 13. How would you improve security in an AWS environment?

- **Identity:** enforce least-privilege IAM, roles over long-lived keys, MFA, and centralized SSO via IAM Identity Center; use SCPs in Organizations to set guardrails.
- **Network:** private subnets, tight security groups/NACLs, VPC endpoints, WAF/Shield at the edge, no unnecessary public exposure.
- **Data:** encrypt at rest (KMS) and in transit; secrets in Secrets Manager with rotation; classify sensitive data (Macie).
- **Detection & response:** enable CloudTrail (org-wide), GuardDuty, Security Hub, and Config across all accounts/regions; alert and automate remediation.
- **Posture management:** patch via Systems Manager, scan images (ECR/Inspector), and run least-privilege CI/CD pipelines.
- **Account structure:** multi-account (Organizations/Control Tower) to isolate environments and limit blast radius.
- **Trade-off:** tighter controls can add friction for developers — invest in guardrails and automation so security is the default path rather than a manual gate.

### 14. How would you improve observability in an AWS environment?

- **Three pillars:** **metrics** (CloudWatch), **logs** (CloudWatch Logs / centralized logging), **traces** (X-Ray / OpenTelemetry/ADOT) — correlate them to debug distributed systems.
- **Instrument the app:** structured logs with correlation IDs, custom business/SLI metrics, distributed tracing across services so you can follow a request end-to-end.
- **Dashboards & alarms:** CloudWatch dashboards for key signals; alarms on SLO-based and golden signals (latency, errors, traffic, saturation) rather than just CPU.
- **Centralize:** aggregate logs/metrics across accounts (CloudWatch cross-account, or a tool like the OpenSearch/Grafana stack) for a single pane of glass.
- **Automate response:** alarms → SNS → on-call (PagerDuty) or auto-remediation (Lambda/SSM); CloudWatch Synthetics for proactive canary checks.
- **Trade-off:** verbose logging and high-cardinality metrics improve insight but raise cost — sample traces, set log retention, and focus on actionable signals over vanity metrics.

### 15. How would you approach an architecture review?

- **Anchor on the goals first:** understand the business requirements, SLAs, scale, compliance, and budget before judging the design — "good" is relative to requirements.
- **Use a framework:** the **AWS Well-Architected Framework** gives the six pillars to evaluate against — Operational Excellence, Security, Reliability, Performance Efficiency, Cost Optimization, and Sustainability.
- **Walk each pillar:** Security (IAM, encryption, network), Reliability (SPOFs, multi-AZ, backups/DR), Performance (right service/sizing, caching), Cost (waste, pricing models), Operations (monitoring, automation, deployments).
- **Identify risks and trade-offs:** surface single points of failure, security gaps, scaling bottlenecks, and over-engineering; note where the team has consciously traded one pillar for another.
- **Prioritize:** rank findings by risk/impact vs. effort, distinguish must-fix from nice-to-have, and give actionable remediations rather than just criticism.
- **Trade-off mindset:** every architecture is a set of compromises — the review's job is to confirm those compromises are deliberate and aligned with the business, not accidental.
