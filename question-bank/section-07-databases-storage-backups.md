# Section 7: Databases, Storage, and Backups

Model answers for the databases, storage, and backup/recovery topics in Amazon/AWS-style cloud and DevOps interviews.

### 1. What is the difference between EBS, EFS, and S3?

EBS is block storage attached to a single EC2 instance (like a virtual disk), tied to one Availability Zone. EFS is a managed NFS file system that many instances can mount concurrently across AZs in a region. S3 is object storage accessed over HTTP APIs, with effectively unlimited capacity and no instance attachment.

_Interviewer is looking for:_ block vs. file vs. object, and single-attach vs. shared vs. API access.

### 2. When would you use S3?

Use S3 for durable, scalable storage of unstructured data: static website assets, backups and snapshots, data-lake and analytics storage, log archives, and large media. It is ideal when you need 11 nines of durability, lifecycle tiering (Standard to Glacier), and HTTP/SDK access rather than a mounted filesystem. It is not suited for low-latency random writes or as a database or OS boot volume.

_Follow-up:_ Pair with CloudFront for low-latency global delivery and lifecycle policies to cut cost.

### 3. What is object storage?

Object storage manages data as discrete objects, each containing the data, metadata, and a unique key/ID, kept in a flat namespace rather than a file hierarchy. Objects are accessed via APIs (GET/PUT) instead of block offsets or file paths, which makes it horizontally scalable and ideal for unstructured data. The tradeoff is that objects are typically immutable (you replace, not edit in place), so it is poor for transactional or random-write workloads.

### 4. What is the difference between RDS and DynamoDB?

RDS is a managed relational database service (PostgreSQL, MySQL, etc.) supporting SQL, joins, and strong schemas, scaled mainly vertically with read replicas. DynamoDB is a fully managed NoSQL key-value/document store offering single-digit-millisecond latency, automatic horizontal scaling, and a serverless on-demand mode. Choose RDS for complex relational queries and transactions; choose DynamoDB for predictable-access, high-throughput, massive-scale workloads.

_Interviewer is looking for:_ relational/SQL vs. NoSQL, and vertical vs. horizontal scaling.

### 5. What is a read replica?

A read replica is an asynchronously replicated, read-only copy of a database used to offload read traffic from the primary, improving read scalability. Because replication is asynchronous it can lag slightly behind, so replicas serve eventually-consistent reads. In RDS, replicas can also be promoted to standalone primaries, and can span regions for read locality or disaster recovery.

_Follow-up:_ How is this different from Multi-AZ? Read replicas are for scaling reads; Multi-AZ is for availability.

### 6. What is Multi-AZ in RDS?

Multi-AZ provisions a synchronous standby instance in a different Availability Zone for high availability, not for read scaling. If the primary fails, RDS automatically fails over to the standby by updating the DNS endpoint, typically within a minute or two. Because replication is synchronous, no committed data is lost on failover.

_Interviewer is looking for:_ synchronous standby, automatic failover, availability (not read scaling, and the standby is not readable in classic RDS Multi-AZ).

### 7. What is the difference between backup and replication?

Replication keeps a continuously updated copy for availability and failover; if data is corrupted or deleted, that bad state replicates too. A backup is a point-in-time copy retained separately so you can restore to a known-good earlier state. Replication protects against infrastructure failure; backups protect against data loss, corruption, and human error. You need both.

### 8. What is RTO?

Recovery Time Objective is the maximum acceptable time to restore a service after an outage; it answers "how long can we be down?" It drives recovery architecture, e.g., a low RTO justifies hot standbys and automated failover, while a higher RTO allows restore-from-backup. It is a business-defined target that the technical design must meet.

### 9. What is RPO?

Recovery Point Objective is the maximum acceptable amount of data loss measured in time; it answers "how much recent data can we afford to lose?" An RPO of five minutes means backups or replication must capture changes at least every five minutes. Lower RPO requires more frequent backups or continuous/synchronous replication.

_Interviewer is looking for:_ RPO = data loss tolerance (time), distinct from RTO = downtime tolerance.

### 10. How would you design backups for a production database?

Use automated daily snapshots plus point-in-time recovery (continuous transaction-log backup) so you can restore to any moment within the retention window. Store backups encrypted, in a separate account or region from the primary to survive a regional outage or account compromise, and set retention to meet compliance and RPO needs. Critically, test restores regularly, since an untested backup is not a backup, and align frequency and architecture to defined RTO/RPO.

_Interviewer is looking for:_ automation, point-in-time recovery, cross-region/account isolation, encryption, and tested restores.

### 11. How would an application in a private subnet connect to a database securely?

Place the database in a private subnet with no route to the internet, and allow connectivity via security groups where the DB security group permits the DB port only from the app's security group. Encrypt traffic in transit with TLS and pull credentials at runtime from Secrets Manager rather than hardcoding them. The app reaches AWS APIs through a NAT gateway or, preferably, VPC endpoints so traffic stays on the AWS network.

_Interviewer is looking for:_ private subnets, security-group-to-security-group rules, TLS, and a secrets store.

### 12. Why should databases usually not be in public subnets?

A public subnet has a route to an internet gateway, exposing the database to the public internet and dramatically widening the attack surface. Databases should sit in private subnets reachable only from application tiers via security groups, following least-privilege and defense-in-depth. Public exposure invites brute-force, scanning, and exfiltration risk with little upside, since app servers (or a bastion) can reach a private DB just fine.

### 13. What is encryption at rest for a database?

Encryption at rest means the stored data, including underlying volumes, snapshots, backups, and replicas, is encrypted on disk, typically with AES-256 keys managed by KMS. It protects data if the physical media or a snapshot is stolen or improperly accessed. In RDS it is enabled at creation and is largely transparent to the application; it complements, but does not replace, encryption in transit (TLS).

_Follow-up:_ You generally cannot encrypt an existing unencrypted RDS instance in place; restore from a snapshot copied with encryption enabled.

### 14. How would you rotate database credentials?

Store credentials in AWS Secrets Manager and enable automatic rotation, which uses a Lambda function to generate a new password, update the database, and update the secret on a schedule. Applications fetch the current secret at runtime, so rotation requires no redeploy. For zero-downtime rotation, use an alternating-users (two-user) strategy so an in-flight credential remains valid during the switch; longer term, prefer IAM database authentication to avoid static passwords entirely.

_Interviewer is looking for:_ a secrets manager, automated scheduled rotation, no hardcoded credentials, and awareness of zero-downtime/IAM auth approaches.

### 15. What would you check if an application cannot connect to RDS?

Work the layers: security group rules (does the DB SG allow the app's SG on the DB port?), network ACLs and subnet routing/AZ placement, and whether the app is using the correct endpoint and port. Then check DNS resolution of the RDS endpoint, credentials and the target database/schema, TLS/SSL requirements, and whether the connection pool is exhausted (max connections). Also confirm the instance status in the console, since it may be failing over, rebooting, or in a maintenance window.

_Interviewer is looking for:_ a structured layer-by-layer approach (network -> security groups -> DNS/endpoint -> auth -> DB state) rather than guessing.
