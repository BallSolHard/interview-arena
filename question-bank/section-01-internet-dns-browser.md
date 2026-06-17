# Section 1: Internet, DNS, and Browser Fundamentals

Foundational networking knowledge. Interviewers use these to check you understand *how the web actually works* before going deeper into AWS.

### What is DNS?
DNS (Domain Name System) is the internet's phone book: it translates human-friendly domain names (`www.amazon.com`) into IP addresses (`205.251.242.103`) that computers route to. It's a distributed, hierarchical system so no single server holds every record.
_Interviewer is looking for: "name → IP resolution" plus awareness it's distributed/cached._

### What happens when you type www.amazon.com into a browser and press Enter?
1) Browser checks its cache, then the OS, then asks a **recursive resolver**. 2) The resolver walks the hierarchy (root → `.com` TLD → Amazon's authoritative nameserver) to get the IP. 3) Browser opens a **TCP** connection to that IP (often via a load balancer/CDN). 4) For HTTPS it does a **TLS handshake**. 5) It sends an HTTP request; the server responds with HTML. 6) Browser parses HTML, fetches CSS/JS/images, and renders the page.
_Interviewer is looking for: a clean DNS → TCP → TLS → HTTP → render story._

### What is the difference between an A record and a CNAME record?
An **A record** maps a name directly to an IPv4 address (AAAA for IPv6). A **CNAME** maps a name to *another name* (an alias), which then resolves to an IP. You can't put a CNAME at the zone apex (`example.com`) — that's why AWS offers Route 53 "Alias" records.

### What is TTL in DNS, and why does it matter?
TTL (Time To Live) is how long, in seconds, a resolver may cache a record before re-querying. High TTL = faster, fewer lookups, but slow to propagate changes. Low TTL = quick failover/migrations but more query load. You typically lower TTL *before* a planned DNS change.

### What is the difference between recursive DNS and authoritative DNS?
A **recursive** resolver does the work *on your behalf* — it chases the answer through the hierarchy and returns the final result (and caches it). An **authoritative** server holds the actual records for a zone and gives the definitive answer for the domains it owns.

### What is the difference between HTTP and HTTPS?
HTTP sends data in plaintext over TCP (port 80). HTTPS is HTTP wrapped in **TLS** (port 443), giving encryption, integrity, and server authentication via certificates. HTTPS prevents eavesdropping and tampering.

### What happens during a TLS handshake?
Client and server agree on a TLS version and cipher, the server presents its **certificate** (which the client validates against a trusted CA), and they establish shared session keys (modern TLS 1.3 uses an ephemeral Diffie-Hellman key exchange for forward secrecy). After that, traffic is encrypted symmetrically. TLS 1.3 does this in roughly one round trip.

### What is the difference between TCP and UDP?
**TCP** is connection-oriented and reliable — it guarantees ordered, complete delivery with handshakes, acknowledgements, and retransmission. **UDP** is connectionless and "fire and forget" — lower overhead and latency but no delivery guarantee. TCP suits web/file transfer; UDP suits DNS, streaming, gaming, VoIP.

### Why does DNS usually use UDP?
DNS queries are small and need to be fast, and UDP avoids the overhead of a TCP handshake. If a response is too large (e.g. zone transfers or large/DNSSEC responses) DNS falls back to TCP.

### What is the difference between latency and bandwidth?
**Latency** is the delay for data to travel (how *soon* the first byte arrives, measured in ms). **Bandwidth** is the volume of data per second (how *much* fits through the pipe). A satellite link can be high-bandwidth but high-latency; the two are independent.

### What is an IP address?
A numeric label identifying a device on a network so traffic can be routed to it. **IPv4** is 32-bit (`192.168.1.10`); **IPv6** is 128-bit to handle address exhaustion.

### What is the difference between a public IP and a private IP?
A **public IP** is globally routable on the internet and must be unique. A **private IP** (RFC 1918 ranges like `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`) is only valid inside a private network and isn't routable on the public internet — devices reach the internet through NAT.

### What is NAT?
Network Address Translation maps private IPs to a public IP (and back) so many internal devices can share one public address for outbound internet access. In AWS this is what a **NAT Gateway** does for private subnets.

### What is a firewall?
A firewall controls network traffic by allowing or denying it based on rules (source/destination IP, port, protocol). In AWS, **Security Groups** (stateful, instance-level) and **NACLs** (stateless, subnet-level) act as firewalls.

### What is the OSI model, and why does it matter?
A 7-layer conceptual model of networking: Physical, Data Link, Network, Transport, Session, Presentation, Application. It matters as a **shared vocabulary for troubleshooting** — e.g. "is this a Layer 4 (TCP) problem or a Layer 7 (HTTP) problem?" An ALB is a Layer 7 load balancer; an NLB is Layer 4.
