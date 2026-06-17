# Glossary — plain-English definitions

Quick reference for terms used in the challenges. Don't memorize — just look up what you need.

| Term | Plain English |
|------|---------------|
| **IAM** | AWS's system for *who can do what*. Users, roles, and permission policies. |
| **IAM policy** | A JSON document listing allowed/denied actions on resources. |
| **Least privilege** | Give exactly the access needed — nothing more. The #1 security principle. |
| **Role** | An identity with **temporary** credentials something can "assume". Safer than keys. |
| **Access key** | A long-lived static credential (id + secret). Can leak — prefer roles/OIDC. |
| **`0.0.0.0/0`** | "The entire internet." Dangerous on sensitive ports. |
| **`*` (wildcard)** | "Everything, no limit." `Action: "*"` = can do anything. |
| **Security group** | A virtual firewall on a resource: what traffic is allowed in/out. |
| **Ingress / Egress** | Inbound traffic / outbound traffic. |
| **SSH (port 22)** | Remote login to a Linux server. Never expose to the whole internet. |
| **S3 bucket** | AWS object storage (files). Should almost never be public. |
| **KMS** | AWS Key Management Service — manages encryption keys. |
| **Encryption at rest / in transit** | Protecting stored data / data moving over the network (TLS). |
| **Terraform** | A tool to describe cloud infrastructure as code (`.tf` files). |
| **CI/CD** | Automated build/test/deploy pipeline triggered by code changes. |
| **OIDC** | Lets a pipeline assume a short-lived AWS role instead of storing keys. |
| **Load balancer (ALB/NLB)** | Spreads traffic across servers; the public entry point. |
| **ARN** | Amazon Resource Name — the unique ID of an AWS resource. |
| **Blast radius** | How much damage is possible if something is compromised. |
