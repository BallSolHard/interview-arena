# Section 3: Load Balancing, Scaling, and Compute

How AWS distributes traffic, scales, and runs your code.

### What is a load balancer?
A component that distributes incoming traffic across multiple backend targets so no single one is overwhelmed. It improves availability (routes around unhealthy targets) and scalability, and provides a single stable entry point.

### What is the difference between an Application Load Balancer and a Network Load Balancer?
**ALB** operates at **Layer 7 (HTTP/HTTPS)** — it can route by path, host, or headers and terminate TLS. **NLB** operates at **Layer 4 (TCP/UDP)** — extremely high performance, ultra-low latency, static IPs, no content-based routing. Use ALB for web apps, NLB for high-throughput/non-HTTP or when you need static IPs.

### What is a target group?
A logical group of backend targets (EC2 instances, IPs, Lambda, or ECS tasks) that a load balancer routes to. The target group defines the protocol/port and the **health check** settings.

### How does a load balancer know which EC2 instances to send traffic to?
Through the **target group** and its **health checks**. The LB periodically probes each registered target (e.g. `GET /health`); only targets passing health checks receive traffic. Auto Scaling registers/deregisters targets automatically.

### How does an Auto Scaling Group work?
An ASG keeps the number of instances between a **min, desired, and max** count using a **launch template**. **Scaling policies** (e.g. target tracking on CPU) add or remove instances based on demand, and it replaces unhealthy instances automatically — giving both elasticity and self-healing across AZs.

### What happens when an Auto Scaling Group launches a new EC2 instance?
It uses the launch template (AMI, instance type, SG, user data) to boot the instance, runs any **user-data** bootstrap, registers it with the target group, and waits for it to pass health checks before sending it traffic. If it fails to come healthy, the ASG terminates and replaces it.

### What happens if an EC2 instance behind a load balancer fails health checks?
The load balancer stops routing traffic to it. If the ASG uses ELB health checks, the ASG terminates the unhealthy instance and launches a replacement to restore desired capacity. Users are unaffected because traffic shifts to healthy instances.

### What is the difference between vertical scaling and horizontal scaling?
**Vertical** = bigger instance (more CPU/RAM) — simple but has a ceiling and usually needs downtime. **Horizontal** = more instances behind a load balancer — virtually unlimited, more resilient, and the AWS-preferred approach. "Scale out, not up."

### How would you design a highly available web application on AWS?
Run instances in an **Auto Scaling Group across multiple Availability Zones**, behind an **ALB**, with a **Multi-AZ RDS** database. Add Route 53 for DNS, CloudFront/CDN for static content, store sessions externally (e.g. ElastiCache/DynamoDB) so any instance can serve any user. No single point of failure.

### What is the difference between EC2, ECS, EKS, and Lambda?
**EC2** = raw virtual machines you manage. **ECS** = AWS-native container orchestration. **EKS** = managed Kubernetes. **Lambda** = serverless functions, no servers to manage, pay per invocation. Control/effort decreases and abstraction increases as you go EC2 → ECS/EKS → Lambda.

### When would you use EC2 instead of Lambda?
For long-running processes, predictable steady high load (cheaper than per-invocation), workloads needing specific OS/kernel/GPU access, large memory, or apps that can't tolerate cold starts or the 15-minute Lambda limit.

### When would you use containers instead of virtual machines?
When you want portability, fast startup, dense packing, and consistent "works on my machine → works in prod" environments, with microservices you deploy and scale independently. VMs give stronger isolation and suit monoliths or workloads needing a full OS.

### What is the difference between a Docker image and a Docker container?
An **image** is the immutable template (filesystem + metadata) built from a Dockerfile. A **container** is a running instance of an image — like a class vs. an object. You can run many containers from one image.

### What is the difference between ECS and Kubernetes?
**ECS** is AWS's proprietary, simpler orchestrator tightly integrated with AWS (often run on Fargate, serverless). **Kubernetes (EKS)** is the open-source, cloud-agnostic, more powerful but more complex standard. ECS for AWS-only simplicity; EKS for portability or existing k8s expertise.

### How would you deploy a containerised application on AWS?
Build the image, push it to **ECR**, then run it on **ECS or EKS** (commonly with **Fargate** so there are no servers to manage), behind an ALB, with an Auto Scaling policy, pulling secrets from Secrets Manager and shipping logs to CloudWatch. CI/CD builds and rolls out new task definitions.
