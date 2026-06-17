# Section 5: Linux, Troubleshooting, and Operations

Hands-on debugging. Interviewers want a **structured method** ("I'd check X, then Y"), not a lucky guess. Always reason from the user → DNS → network → load balancer → server → app → database.

### An EC2 instance is unreachable over SSH. How would you troubleshoot it?
Work outside-in: 1) Is the instance **running** and status checks passing? 2) Does the **Security Group** allow port 22 from your IP? 3) Does the **NACL** allow 22 inbound *and* the ephemeral ports outbound? 4) Is it in a **public subnet with an IGW route** and a public IP? 5) Right **key pair** and username? 6) Is `sshd` actually up (check system log / use SSM Session Manager as a backdoor)? 7) Disk full or instance unhealthy?
_Interviewer is looking for: network layers (SG/NACL/route) before blaming the OS._

### A website is down. How would you troubleshoot it from first principles?
Confirm scope (everyone or just me?). Then layer by layer: **DNS** resolves? (`dig`) → **TCP** connects on 443? (`curl -v`, `telnet`) → **TLS** valid? → **HTTP** status returned? (4xx vs 5xx tells you app vs server) → load balancer **health checks** passing? → backend instances healthy? → **app logs** and **database** reachable? Narrow the layer, then dig in.

### An application is slow in production. How would you investigate?
Define "slow" with metrics (latency p50/p95/p99, error rate). Check the **four golden signals**: latency, traffic, errors, saturation. Look at CPU/memory/disk/network on the hosts, database slow queries and locks, downstream dependency latency, and recent **deploys/config changes**. Use traces (X-Ray) to find which hop is slow.

### How do you check CPU and memory usage on a Linux server?
`top` or `htop` (live), `free -h` (memory), `vmstat 1`, `uptime` (load average). For CPU per process, sort `top` by CPU. CloudWatch shows historical trends.

### How do you find which process is using the most CPU?
`top` (press `P` to sort by CPU) or `htop`, or `ps aux --sort=-%cpu | head`. For sustained sampling, `pidstat 1`.

### How do you check open ports on a Linux server?
`ss -tulpn` (modern) or `netstat -tulpn` (older) to list listening sockets and the owning process. `lsof -i :8080` shows what's on a specific port.

### How would you check if a server can reach another server?
`ping <host>` (basic reachability/ICMP), `curl -v http://host:port` or `nc -zv host port` (TCP to a specific port — better since ICMP is often blocked), `traceroute` to see the path, `dig` to confirm DNS resolves.

### What is curl used for?
A command-line tool to make HTTP(S) and other protocol requests. Great for testing endpoints, inspecting status codes and headers (`curl -v`, `curl -I`), reproducing API calls, and checking connectivity/TLS from a server.

### What is dig used for?
Querying DNS. It shows how a name resolves, which record types exist, the answer's TTL, and which server answered (`dig www.example.com`, `dig +short`, `dig @8.8.8.8 example.com`). Used to diagnose DNS issues.

### What is traceroute used for?
Showing the network path (hops/routers) packets take to a destination and the latency at each hop, to locate **where** along the route traffic is slow or dropping.

### What is the difference between a 4xx and a 5xx HTTP error?
**4xx = client error** — the request was bad (wrong URL, missing auth, forbidden). **5xx = server error** — the request was fine but the server/backend failed. This split tells you which side to investigate first.

### What does a 403 error mean?
**Forbidden** — the server understood the request but refuses to authorize it. Common causes: missing/insufficient permissions, S3 bucket policy/ACL blocking access, WAF rule, or invalid credentials.

### What does a 502 error mean?
**Bad Gateway** — a proxy/load balancer got an invalid or no response from the upstream/backend. Often the app crashed, isn't listening on the expected port, or the target group has no healthy targets.

### What does a 504 error mean?
**Gateway Timeout** — the proxy/load balancer waited for the backend but it didn't respond in time. Usually a slow/overloaded backend, a long query, or a timeout shorter than the work takes.

### How would you troubleshoot high disk usage on a Linux server?
`df -h` to find the full filesystem, then `du -sh /*` (drill down) or `du -h --max-depth=1 /var | sort -h` to find the big directories. Common culprits: runaway **logs** (check `/var/log`), Docker images/volumes (`docker system df`), temp files, or core dumps. Also check for deleted-but-open files (`lsof | grep deleted`) holding space.
