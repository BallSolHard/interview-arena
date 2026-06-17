# Section 2: AWS Networking Fundamentals

How traffic moves inside AWS. This is the backbone of almost every AWS design question.

### What is a VPC?
A Virtual Private Cloud is your own logically isolated network inside AWS, with its own IP range (CIDR block), subnets, route tables, and gateways. You control everything about how resources inside it communicate and connect to the internet.

### What is the difference between a public subnet and a private subnet?
A **public subnet** has a route to an Internet Gateway, so resources with public IPs can be reached from / reach the internet directly. A **private subnet** has no such route — resources there can't be reached directly from the internet (used for app servers and databases).

### What makes a subnet public?
A subnet is "public" when its **route table has a route to an Internet Gateway** (`0.0.0.0/0 → igw-…`) *and* the instance has a public IP. Without that IGW route, it's private — the subnet type isn't a setting, it's defined by routing.
_Interviewer is looking for: the route-to-IGW answer, not "I ticked a box."_

### What is an Internet Gateway?
A horizontally scaled, highly available VPC component that allows communication between resources in your VPC and the internet. It performs NAT for instances with public IPs. One IGW per VPC.

### What is a NAT Gateway?
A managed service that lets instances in a **private** subnet make **outbound** internet connections (e.g. download updates) while preventing the internet from initiating inbound connections to them. It lives in a public subnet and uses an Elastic IP.

### A private EC2 instance needs outbound internet access. How would you set that up?
Place a **NAT Gateway in a public subnet**, then add a route in the *private* subnet's route table sending `0.0.0.0/0` to that NAT Gateway. The private instance now reaches the internet outbound, but nothing on the internet can reach it directly. (For AWS-service traffic only, a VPC Endpoint is cheaper.)

### What is the difference between a route table and a security group?
A **route table** decides *where* traffic goes (which gateway/target for a destination CIDR) — it's about routing/direction. A **security group** decides *whether* traffic is allowed to a resource (allow rules by port/protocol/source) — it's a firewall. Routing ≠ permission.

### What is the difference between a Security Group and a NACL?
**Security Group**: instance-level, **stateful** (return traffic auto-allowed), allow-rules only. **NACL**: subnet-level, **stateless** (must allow both directions explicitly), supports allow *and* deny rules and is evaluated by rule number. SGs are your primary control; NACLs are a coarse second layer.

### When would you use NACLs?
For subnet-wide coarse controls or explicit **denies** that Security Groups can't express — e.g. blocking a known-bad IP range across an entire subnet, or adding a defense-in-depth boundary between tiers.

### How would you secure a VPC?
Use private subnets for app/DB tiers, least-privilege Security Groups (reference SGs instead of wide CIDRs), NACLs for coarse boundaries, NAT Gateways for outbound-only access, VPC Endpoints to keep AWS traffic off the internet, enable VPC Flow Logs, and avoid putting databases in public subnets.

### What is VPC peering?
A private, one-to-one network connection between two VPCs so they route to each other using private IPs. It's **not transitive** (A↔B and B↔C does not give A↔C) and CIDR ranges must not overlap.

### What is AWS Transit Gateway?
A managed hub-and-spoke router that connects many VPCs (and on-prem via VPN/Direct Connect) through a single central gateway, solving the scaling/transitivity problems of mesh VPC peering. One attachment per VPC instead of N² peerings.

### What is a VPC Endpoint?
A way to connect privately to AWS services without traversing the public internet. **Gateway endpoints** (S3, DynamoDB) add a route-table entry; **Interface endpoints** (PrivateLink) put an ENI with a private IP in your subnet for most other services.

### When would you use a VPC Endpoint instead of a NAT Gateway?
When the traffic is to **AWS services** (e.g. S3, DynamoDB, ECR, Secrets Manager). An endpoint keeps that traffic on the AWS private network — more secure and avoids NAT data-processing charges. A NAT Gateway is for general internet egress to arbitrary destinations.

### How would two applications in different VPCs communicate privately?
Options: **VPC peering** (simple, two VPCs), **Transit Gateway** (many VPCs / hub-and-spoke), or **AWS PrivateLink** (expose a single service privately without sharing the whole network). Choice depends on scale and how much of the network you want to expose.
