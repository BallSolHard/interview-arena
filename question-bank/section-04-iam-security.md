# Section 4: IAM and Security

Identity, access, and protecting an AWS account. Security questions are where candidates most often get filtered — know least privilege cold.

### What is IAM?
Identity and Access Management is the AWS service that controls **who** (authentication) can do **what** (authorization) on **which resources**. It manages users, groups, roles, and policies, and is global to your account.

### What is the difference between an IAM user and an IAM role?
A **user** is a permanent identity with long-lived credentials (password/access keys) for a specific person or app. A **role** is an identity with **temporary** credentials that can be *assumed* by trusted entities (an EC2 instance, a Lambda, another account, a federated user). Roles avoid long-lived secrets.

### Why should applications use IAM roles instead of access keys?
Roles provide **temporary, automatically rotated** credentials delivered via the instance/Lambda metadata, so there are no long-lived keys to leak, hard-code, or rotate manually. A leaked access key is a classic breach cause; roles eliminate that whole class of risk.

### What is the principle of least privilege?
Grant each identity **only the permissions it needs to do its job, and nothing more**. Start from deny, add specific actions on specific resources, and avoid `Action: "*"` / `Resource: "*"`. It limits blast radius if credentials are compromised.

### What is the difference between authentication and authorization?
**Authentication** = proving *who you are* (login, MFA, credentials). **Authorization** = deciding *what you're allowed to do* once authenticated (policies/permissions). AuthN first, then AuthZ.

### What is MFA, and why is it important?
Multi-Factor Authentication requires a second factor (a TOTP app, hardware key) on top of a password. Even if the password is stolen, an attacker can't log in without the second factor. Essential for the root account and all privileged users.

### What is an IAM policy?
A JSON document that defines permissions as a list of statements, each with an **Effect** (Allow/Deny), **Action** (API operations), **Resource** (ARNs), and optional **Condition**. Attaching it to a user/group/role grants those permissions. Explicit Deny always wins.

### What is the difference between an identity-based policy and a resource-based policy?
An **identity-based** policy is attached to a user/group/role and says what *that identity* can do. A **resource-based** policy is attached to a resource (e.g. an S3 bucket policy) and says *who* can access *that resource*. Cross-account access often needs both sides to agree.

### What does sts:AssumeRole mean?
It's the STS API call that lets a trusted principal **take on a role** and receive temporary security credentials for it. This is the mechanism behind cross-account access, EC2 instance roles, and federated/SSO access — short-lived credentials instead of permanent keys.

### A junior developer needs access to deploy an application to AWS. How would you give them access securely?
Don't hand out access keys. Use **IAM Identity Center (SSO)** with MFA, put them in a group with a **least-privilege role** scoped to the needed services/environment, ideally restricted to a non-prod account, and make production deploys go through a **CI/CD pipeline** (which assumes a role) rather than their laptop. Audit via CloudTrail.

### How would you store secrets securely for an application?
Use **AWS Secrets Manager** or **SSM Parameter Store (SecureString)** — never hard-code secrets in code, env files committed to git, or AMIs. The app retrieves them at runtime via its IAM role, encrypted with KMS, with rotation enabled.

### What is AWS Secrets Manager?
A managed service to store, encrypt (via KMS), retrieve, and **automatically rotate** secrets like database passwords and API keys. Apps fetch them at runtime using IAM permissions, with full CloudTrail audit of access.

### What is KMS?
AWS Key Management Service manages encryption keys and performs encrypt/decrypt operations. It integrates with most AWS services for encryption at rest (S3, EBS, RDS, Secrets Manager), supports key policies and rotation, and logs key usage in CloudTrail.

### What is encryption at rest versus encryption in transit?
**At rest** protects stored data (disks, databases, objects) — e.g. EBS/S3/RDS encryption via KMS. **In transit** protects data moving over the network — e.g. TLS/HTTPS. A secure system uses both.

### How would you investigate suspicious activity in an AWS account?
Start with **CloudTrail** (who did what, when, from where), check **GuardDuty** findings, review **VPC Flow Logs** for unusual traffic, and inspect CloudWatch/Config. Identify the principal, scope the blast radius, revoke/rotate compromised credentials, and isolate affected resources.
