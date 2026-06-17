# Section 8: Monitoring, Logging, and Observability

Knowing your system's health and being able to answer "what's happening right now?" and "why did it break?"

### What is monitoring?
Continuously collecting and watching metrics about a system's health and performance (CPU, latency, error rate) so you can detect problems, often via dashboards and alerts. It answers "**is the system healthy?**"

### What is logging?
Recording discrete, timestamped events the system emits (requests, errors, state changes) for debugging, auditing, and analysis. Logs answer "**what exactly happened?**" — centralize them (e.g. CloudWatch Logs) so they're searchable.

### What is alerting?
Automatically notifying humans (or systems) when a metric crosses a threshold or a condition is met, so problems get attention fast — ideally *before* users notice. Good alerts are actionable and tied to symptoms users care about.

### What is the difference between metrics, logs, and traces?
**Metrics** = numeric measurements over time (cheap, aggregate — "error rate is 5%"). **Logs** = detailed event records ("request X failed because…"). **Traces** = the path of a single request across services, showing where time was spent. Together they're the "three pillars of observability."

### What is CloudWatch?
AWS's monitoring and observability service: collects **metrics**, **logs**, sets **alarms**, builds dashboards, and triggers automated actions. It's the default place AWS services publish operational data.

### What is CloudTrail?
A service that records **API activity** in your AWS account — who did what, when, from where. It's the audit log for governance, compliance, and security investigations (e.g. "who deleted this bucket?"). Distinct from CloudWatch, which is about performance/health.

### What is VPC Flow Logs?
A feature that captures metadata about **IP traffic** going to and from network interfaces in a VPC (source/dest, ports, accept/reject, bytes). Used for network troubleshooting, security analysis, and detecting unexpected connections.

### What is GuardDuty?
A managed **threat detection** service that continuously analyzes CloudTrail, VPC Flow Logs, and DNS logs using ML/threat intel to flag suspicious activity (e.g. crypto-mining, compromised credentials, port scans) with prioritized findings — no agents to deploy.

### What alerts would you set up for a production web application?
Symptom-based: high **error rate** (5xx), high **latency** (p95/p99), low healthy-host count / failed health checks, high CPU/memory/disk saturation, queue backlog, and failed deployments. Page on user-facing symptoms; use lower-severity notifications for capacity trends.

### What metrics would you check if users say the app is slow?
Latency percentiles (p50/p95/p99), request rate/traffic, error rate, CPU/memory/disk and network saturation on the hosts, database query latency and connection counts, downstream dependency latency, and load balancer surge queue / target response time. Traces to pinpoint the slow hop.

### How would you detect a failed deployment?
Watch error rate, latency, and health-check status during/after rollout and compare to a baseline; alarm if they regress. Combine with deployment tooling that auto-rolls-back on alarm (e.g. CodeDeploy + CloudWatch alarms) and smoke tests post-deploy.

### How would you know if an Auto Scaling Group is scaling properly?
Watch the ASG metrics: desired vs. in-service instance counts, the scaling-policy trigger metric (e.g. CPU), and scaling activity history/events. Alarm if desired ≠ healthy for too long, or if it's hitting the **max** (under-provisioned) or flapping (thresholds need tuning).

### What should a good production dashboard show?
The key user-facing signals at a glance: request rate, error rate, latency percentiles, and saturation (the **four golden signals** / RED/USE method), plus dependency health and recent deploy markers. Focused enough to assess health in seconds, not 50 noisy graphs.

### What makes an alert useful?
It's **actionable** (a human can do something), tied to a **user-facing symptom**, has the right threshold (few false positives), includes context/runbook links, and routed to the right people. An alert nobody acts on is noise.

### What is alert fatigue?
When too many alerts — especially noisy, non-actionable, or false-positive ones — desensitize the team, so real incidents get ignored or missed. The fix: alert on symptoms not causes, tune thresholds, deduplicate, and delete alerts nobody acts on.
