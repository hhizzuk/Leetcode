# Fortinet: Technical Support Engineer (Job 24620, Sunnyvale, Hybrid)
## Hiring Manager Interview Prep

**Interview:** 1:00–2:00 PM PST, Microsoft Teams, **camera on**
**Interviewer:** Rakesh Goyal
**Stage:** Round 2. The recruiter call was round 1. This is the first conversation with the hiring manager.

---

## 0. TL;DR: Is it technical or behavioral?

**Expect both, but mostly technical.** Plan on roughly **60–70% networking and troubleshooting questions** and **30–40% behavioral and customer questions**.

Here's why:

1. **Past candidates say Fortinet "manager" rounds are technical.** Several Glassdoor reports describe the hiring manager round as a full technical screen:
   - *"pre-screen round with the manager… for an hour with full technical and some scenario questions"* (Technical Support Specialist, 2022)
   - *"technical interview of 30 mins with manager… OSI model, routing, switching scenarios, firewalls… VPNs, IPSec, SSL/TLS… Linux… troubleshooting scenarios"* (Burnaby, 2022, got an offer)
   - *"2 technical rounds… online meeting with technical manager"* (Ottawa)
2. **Your interviewer appears to be an engineer, not an HR-style manager.** A public LinkedIn profile for a *Rakesh Goyal, Principal Engineer at Fortinet* (since 2014) lists about 15 years of **Cisco system test**: Catalyst 6500, Nexus, OSPF, BGP, VLANs, spanning tree, HSRP/VRRP, multicast, and L3 routing. I'm assuming this is the same person (same name, Fortinet, Bay Area), but I can't confirm it. If it is, **expect L2/L3 networking depth**: VLANs, STP, ARP, routing, and OSPF/BGP basics.
3. **The job description is technical.** It names L2/L3/L4/L7, TCP/IP, UDP, SSH, TLS/SSL, HTTP(S), proxies, VLANs, routing, packet captures, and lab reproduction.
4. **The behavioral part focuses on customers.** One candidate wrote: *"On Manager round – it will be focused on Customer behavior and satisfaction."* (Plano, TX)

> **The most useful advice found (from a former Fortinet TAC coworker on r/fortinet):**
> *"The majority of new hires don't have any Fortinet experience so don't worry too much about that. It's somewhat easy to teach the Fortinet specifics but it's really difficult to get right mindset when it comes to troubleshooting. If you can… logically go through the packet/protocol flow to determine where the issue is, you are likely going to do well. If you… do dartboard troubleshooting and try 'fixes' until something sticks, it'll be a rough test/interview."*

**What they're grading:**
1. Do you understand how packets move (OSI, TCP/IP, ARP, DNS, routing)?
2. Can you troubleshoot **methodically, layer by layer**?
3. Are you calm, clear, and pleasant with customers?
4. Can you learn fast? (One candidate was asked, *"Can you learn from zero how to use our products?"*)

---

## 1. What the full process probably looks like

These are reported processes. They vary by team and office.

| Step | What happens | Source |
|---|---|---|
| 1. Recruiter / HR screen | Background, why Fortinet, work authorization, salary | ✅ done |
| **2. Hiring manager (this one)** | **Mixed technical and behavioral, about 1 hr** | Glassdoor reports |
| 3. Online test (sometimes) | HackerRank or multiple choice: networking, security, Linux, sometimes math and logic | Glassdoor, Reddit 2026 |
| 4. Team technical interview | Deeper troubleshooting scenarios, sometimes a topology diagram | Glassdoor |
| 5. Possible extra steps | A Sept 2026 Reddit post (non-US support role) mentions an **NSE4 cert "apparently a prerequisite now"** and a closed-book onsite test (about 20 technical + 20 math/logic questions) | r/fortinet |

The average time to hire for this role is about **49 days** (Glassdoor). Glassdoor rates the difficulty **3.2/5**, and 66% of candidates call the experience positive.

**Ask Rakesh at the end:** *"What do the next steps in the process look like?"*

---

## 2. What this job actually is (in plain English)

You'd work in **TAC (Technical Assistance Center)**, which Fortinet calls **FortiCare support**. Customers (companies) buy Fortinet security products. When something breaks, like users can't reach a website, a VPN tunnel keeps dropping, or email is blocked, they open a ticket or call. You:

1. **Collect data:** configs, logs, **packet captures**, debug output
2. **Analyze** it to find where in the network path the problem is
3. **Recommend a fix** or workaround
4. **Reproduce** the problem in a **lab** if it looks like a bug, then work with engineering
5. **Communicate** with the customer the whole time, often on live remote sessions

### Fortinet products you should be able to name

| Product | What it is | Why it matters here |
|---|---|---|
| **FortiGate** | Their flagship **firewall** (NGFW). Runs **FortiOS**. | Most TAC cases are FortiGate cases |
| **FortiMail** | **Email security gateway** (spam, phishing, malware) | The job description says "Mail Security Gateways" |
| **FortiWeb** | **Web Application Firewall** (WAF), a reverse proxy protecting web servers | The job description says "Proxy, content-based routing, URL modification" |
| **FortiADC** | **Application Delivery Controller** (load balancer) | Content-based routing and URL rewriting are ADC features |
| FortiManager / FortiAnalyzer | Central management and logging | Good to know the names |
| FortiAuthenticator / FortiToken | Authentication (LDAP, RADIUS, SSO, **2FA**) | The job description says "authentication protocols, 2-factor" |
| **Security Fabric** | Their term for all products working together | Buzzword to drop once |
| **NSE certifications** | Fortinet's certs (NSE 1–8). **NSE4 = FortiGate admin** | NSE 1–3 are free online. Mention you've started them. |

> **Inference (not confirmed):** The job description's unusual mix of *"Proxy, content-based routing, URL modification, Cloud deployments, Mail Security Gateways"* hints this Sunnyvale team may support **FortiWeb / FortiADC / FortiMail / cloud** products rather than only FortiGate. **Ask:** *"Which product lines does this team support?"*

**Company facts to know:** HQ in **Sunnyvale**. Founded **2000** by brothers **Ken Xie** (CEO) and **Michael Xie**. NASDAQ: **FTNT**. Known for custom **ASIC chips** (security processors) that make FortiGates fast. They claim **890,000+ customers**. Threat research arm: **FortiGuard Labs**.

---

## 3. Study priority (if you only have a few days)

Study in this order. Spend most of your time on 🔴.

| Priority | Topic | Section |
|---|---|---|
| 🔴 | OSI model + example protocols per layer | §4.1 |
| 🔴 | "What happens when you type google.com" (the life of a packet) | §4.2 |
| 🔴 | TCP vs UDP, 3-way handshake, common ports | §4.3 |
| 🔴 | IP addressing, subnetting, ARP, DHCP, DNS, NAT | §4.4 |
| 🔴 | Troubleshooting method + 3 practiced scenarios | §5 |
| 🔴 | Your 2-min intro + 4 STAR stories | §6 |
| 🟠 | VLANs, switching, STP | §4.5 |
| 🟠 | Routing: static, default route, OSPF and BGP basics | §4.6 |
| 🟠 | Firewalls (stateful), IPS, proxy, TLS/SSL, HTTP | §4.7–4.9 |
| 🟠 | VPN: IPsec vs SSL VPN | §4.10 |
| 🟡 | Packet capture / Wireshark, Linux and Windows commands | §4.11–4.12 |
| 🟡 | Auth: LDAP, RADIUS, SSO, 2FA. Email: SMTP, SPF/DKIM/DMARC | §4.13–4.14 |
| 🟡 | FortiGate CLI debug commands (bonus points) | §4.15 |

**Rule for every answer:** explain it **simply first** (1–2 sentences), then add detail only if they ask. One candidate said they lost points by *"going into unnecessary details."*

---

## 4. Technical crash course

### 4.1 OSI model 🔴 (asked in almost every report)

Mnemonic, top to bottom: **A**ll **P**eople **S**eem **T**o **N**eed **D**ata **P**rocessing

| # | Layer | Job | Unit (PDU) | Examples | Devices |
|---|---|---|---|---|---|
| 7 | Application | What the user's app speaks | Data | HTTP, HTTPS, DNS, SMTP, SSH, FTP, LDAP | Proxy, WAF, L7 firewall |
| 6 | Presentation | Encoding, encryption, compression | Data | TLS/SSL*, JPEG, ASCII | |
| 5 | Session | Open/close conversations | Data | NetBIOS, RPC | |
| 4 | Transport | End-to-end delivery, **ports** | **Segment** (TCP) / Datagram (UDP) | **TCP, UDP** | Firewall (stateful), load balancer |
| 3 | Network | Logical addressing, **routing** between networks | **Packet** | **IP**, ICMP, OSPF, BGP, IPsec | **Router**, L3 switch, firewall |
| 2 | Data Link | Delivery on the **local** network, **MAC addresses** | **Frame** | Ethernet, **ARP**\*\*, VLAN (802.1Q), STP, Wi-Fi 802.11 | **Switch**, bridge |
| 1 | Physical | Bits on the wire | Bits | Cables, fiber, radio | Hub, repeater, NIC |

\*TLS is often placed at L6, but in practice it sits between L4 and L7. Say *"TLS sits between transport and application."*
\*\*ARP sits between L2 and L3. It maps an IP to a MAC.

**TCP/IP model comparison** (asked in a 2026 report): 4 layers.
- **Application** = OSI 5+6+7
- **Transport** = OSI 4
- **Internet** = OSI 3
- **Network Access / Link** = OSI 1+2

**Why support engineers care:** troubleshoot **bottom-up**. Is the link up (L1)? Is there ARP / a MAC entry (L2)? Can I ping it, and is there a route (L3)? Is the port open, or is the firewall blocking it (L4)? Is it an app, cert, or DNS issue (L7)?

### 4.2 "What happens when you type www.google.com and press Enter?" 🔴

This is a classic question. A 2022 report asked it as *"Life of an IP address from a source to destination."* Practice saying it out loud in about 90 seconds:

1. **DNS:** The browser needs Google's IP. It checks the browser cache, then the OS cache, then asks the configured DNS server over **UDP 53**. The resolver walks root → `.com` → google.com's servers and returns an **A record** (IPv4) or AAAA (IPv6).
2. **Same subnet or remote?** The PC compares the destination IP with its own IP and subnet mask. Google is remote, so the packet must go to the **default gateway**.
3. **ARP:** To send a frame to the gateway, the PC needs the gateway's **MAC address**. It broadcasts *"Who has 192.168.1.1?"* and the gateway replies with its MAC.
4. **TCP 3-way handshake** to port **443**: SYN → SYN-ACK → ACK.
5. **TLS handshake:** The server sends its **certificate**, the client verifies it against trusted CAs, and both sides agree on keys.
6. **Routing / NAT:** The packet leaves the PC. The router or firewall does **NAT** (private IP → public IP), and routers forward it hop by hop using their routing tables. At every hop the **MAC addresses change** but the **IP addresses stay the same** (except where NAT rewrites them).
7. **Firewall checks** along the way: policy match, session table, possibly IPS / web filter / SSL inspection.
8. **HTTP request:** `GET /` is sent inside TLS. The server replies **200 OK** with HTML.
9. **The browser renders the page**, making more requests for images, CSS, and JS.
10. **Connection close:** FIN/ACK, or the connection is kept alive for reuse.

### 4.3 TCP vs UDP, handshake, ports 🔴

| | **TCP** | **UDP** |
|---|---|---|
| Connection | Connection-oriented (handshake) | Connectionless |
| Reliability | Guaranteed, ordered, retransmits | Best effort, no retransmit |
| Overhead | Higher | Lower, faster |
| Use for | Web, email, SSH, file transfer | DNS, DHCP, VoIP, video, gaming, NTP, SNMP, syslog |

**3-way handshake:** Client → **SYN** → Server → **SYN-ACK** → Client → **ACK**. The connection is established.
**Close:** FIN → ACK → FIN → ACK (4-way), or a **RST** for an abrupt reset.

**Troubleshooting tie-in (good to say):**
- **SYN sent, no SYN-ACK** → something is dropping it: a firewall, a routing problem, the server is down, or there's no return route.
- **SYN answered with RST** → the host is reachable but **nothing is listening on that port** (or a firewall is actively rejecting).
- **Handshake OK but the app fails** → the problem is higher up (TLS, app, auth).

**Ports to memorize:**

| Port | Protocol | Port | Protocol |
|---|---|---|---|
| 20/21 | FTP | 389 / 636 | LDAP / LDAPS |
| 22 | **SSH** | 443 | **HTTPS** |
| 23 | Telnet | 500 / 4500 | **IPsec IKE / NAT-T** (UDP) |
| 25 | **SMTP** | 514 | Syslog (UDP) |
| 53 | **DNS** (UDP, TCP for big responses and zone transfers) | 587 / 465 | SMTP submission |
| 67/68 | **DHCP** (UDP) | 1812/1813 | **RADIUS** |
| 80 | **HTTP** | 3389 | RDP |
| 110 / 143 | POP3 / IMAP | 123 | NTP |
| 161/162 | SNMP | 179 | **BGP** (TCP) |

### 4.4 IP addressing, subnetting, ARP, DHCP, DNS, NAT 🔴

**IPv4:** 32 bits, written as 4 octets (`192.168.1.10`). The **subnet mask** says which part is the network: `/24` = `255.255.255.0`.

**Private ranges (RFC 1918):** `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`.
**Other special ranges:** `127.0.0.1` is loopback. `169.254.x.x` is **APIPA**, which means *DHCP failed*. That's a great troubleshooting clue.

**Subnetting cheat sheet** (usable hosts = addresses − 2):

| CIDR | Mask | Addresses | Usable hosts |
|---|---|---|---|
| /24 | 255.255.255.0 | 256 | 254 |
| /25 | 255.255.255.128 | 128 | 126 |
| /26 | 255.255.255.192 | 64 | 62 |
| /27 | 255.255.255.224 | 32 | 30 |
| /28 | 255.255.255.240 | 16 | 14 |
| /29 | 255.255.255.248 | 8 | 6 |
| /30 | 255.255.255.252 | 4 | 2 (point-to-point links) |

Worked example: `192.168.10.70/26`. A /26 has blocks of 64: 0, 64, 128, 192. So the **network** is `.64`, the **broadcast** is `.127`, and the usable range is `.65–.126`.

**Subnet vs VLAN** (a Reddit commenter said many *senior* candidates can't answer this):
- A **subnet** is an **L3** concept: a range of IP addresses.
- A **VLAN** is an **L2** concept: a logical broadcast domain on a switch.
- Usually **1 VLAN = 1 subnet**, and you need a **router or L3 device** to move traffic between them.

**ARP:** maps an **IP → MAC** on the local network. The request is a **broadcast**; the reply is unicast. The result is cached in the **ARP table** (`arp -a`).

**DHCP (DORA):** **D**iscover (broadcast) → **O**ffer → **R**equest → **A**ck. It gives the client an IP, mask, default gateway, and DNS servers. It uses UDP 67/68. If the server is on another subnet, the router needs a **DHCP relay** (`ip helper-address`).

**DNS record types:**
- **A** = IPv4, **AAAA** = IPv6
- **CNAME** = alias
- **MX** = mail server (important for FortiMail)
- **PTR** = reverse lookup
- **TXT** = used for SPF/DKIM/DMARC
- **NS** = name server

**NAT:**
- **SNAT / PAT** ("overload"): many private IPs share one public IP, using different source ports. This is how home and office internet works.
- **DNAT / port forwarding / VIP:** a public IP:port maps to an internal server. On a FortiGate this is called a **VIP (Virtual IP)**.

### 4.5 Switching, VLANs, STP 🟠

- A **switch** learns **MAC addresses** by reading the *source* MAC of incoming frames and stores them in its **MAC address table**. Unknown destination → it **floods** the frame out all ports in that VLAN.
- **Hub vs switch vs router:** a hub repeats bits to all ports (L1). A switch forwards by MAC (L2). A router forwards by IP between networks (L3).
- **VLAN:** splits one physical switch into multiple broadcast domains, for security and less broadcast traffic.
  - **Access port** = 1 VLAN, untagged (for a PC).
  - **Trunk port** = many VLANs, **802.1Q tagged** (switch-to-switch, switch-to-firewall).
  - **Native VLAN** = the untagged VLAN on a trunk.
- **Inter-VLAN routing:** done by a router ("router-on-a-stick"), an **L3 switch** (SVIs), or a **firewall** (e.g., VLAN sub-interfaces on a FortiGate).
- **STP (Spanning Tree, 802.1D):** prevents **L2 loops**, which cause broadcast storms because Ethernet frames have no TTL.
  - Steps: elect a **root bridge** (lowest bridge ID = priority + MAC). Each switch picks a **root port** (best path to root). Each segment gets a **designated port**. Everything else is **blocking**.
  - Port states (classic): Blocking → Listening → Learning → Forwarding (+ Disabled).
  - **RSTP (802.1w)** converges faster. **MSTP** maps many VLANs to a few STP instances.

### 4.6 Routing 🟠 (likely, given the interviewer's background)

- A **router** looks at the destination IP and picks the **most specific matching route** (**longest prefix match**). `/32` beats `/24`, which beats `/0`.
- **Default route:** `0.0.0.0/0`, meaning "everything else goes here" (usually toward the internet).
- **Route preference** when two sources offer the same prefix: lower **administrative distance** wins. Cisco: connected 0, static 1, eBGP 20, OSPF 110, RIP 120. FortiGate: static 10, OSPF 110, eBGP 20.
- **Static vs dynamic:** static is manual and simple but doesn't adapt. Dynamic protocols learn routes automatically.
- **A classic gotcha:** *"I can reach the server but it can't reply"* → **no return route** or **asymmetric routing**. Firewalls drop asymmetric traffic because they never saw the SYN.

**OSPF** (link-state, interior gateway protocol):
- Routers exchange link-state info and each runs **Dijkstra (SPF)** to build a map. The metric is **cost** (based on bandwidth).
- Uses **areas**, and **Area 0 is the backbone**.
- Router types: **Internal**, **ABR** (area border), **ASBR** (connects to an outside routing domain), and **Backbone** routers.
- On broadcast networks (Ethernet), a **DR / BDR** is elected to cut down on traffic.
- **Neighbor states:** Down → Init → **2-Way** → ExStart → Exchange → Loading → **Full**.
- **Why neighbors get stuck:** mismatched area ID, hello/dead timers, subnet/mask, authentication, or **MTU** (MTU mismatch typically gets stuck in **ExStart/Exchange**). Also check that ACLs or firewalls aren't blocking OSPF (IP protocol **89**, multicast 224.0.0.5/6).

**BGP** (path-vector, the routing protocol *between* organizations and ISPs):
- Runs over **TCP 179**. **eBGP** is between different AS numbers; **iBGP** is within one AS.
- Path selection uses attributes: weight (Cisco), **local preference**, **AS-path length**, origin, **MED**, and more.
- **Neighbor states:** Idle → Connect → Active → OpenSent → OpenConfirm → **Established**.
- Stuck in **Active** usually means the TCP session can't form: wrong neighbor IP or AS, an ACL or firewall blocking 179, or no route to the peer.

**Distance-vector vs link-state:**
- Distance-vector (RIP): each router tells its neighbors "here are the routes I know." It's "routing by rumor."
- Link-state (OSPF): every router learns the full map and computes paths itself.

**HSRP / VRRP:** first-hop redundancy. Two routers share a virtual gateway IP so hosts don't lose their gateway if one router dies.

### 4.7 Firewalls, IPS, and inspection 🟠

- **Stateless (packet filter / ACL):** checks each packet alone against the rules. Return traffic must be explicitly allowed.
- **Stateful firewall:** tracks **sessions** in a **session table**. If outbound traffic is allowed, the return traffic is allowed automatically. FortiGate is stateful.
- **NGFW (next-gen firewall):** stateful + **application awareness (L7)** + IPS + web filtering + antivirus + SSL inspection + user identity.
- **Policy order:** firewall policies are evaluated **top-down, first match wins**. There's an **implicit deny** at the bottom. A common customer mistake is a broad rule above a specific one.
- **IDS vs IPS:** an IDS **detects** and alerts (passive, often on a copy of traffic). An IPS sits **inline** and **blocks**. Both use signatures and anomaly detection.
- **Flow-based vs proxy-based inspection** (FortiGate):
  - **Flow-based** scans packets as they pass. It's faster and uses less memory.
  - **Proxy-based** buffers the whole file or object before scanning. It's more thorough and slightly slower.
- **SSL/TLS inspection (deep inspection):** the firewall acts as a man-in-the-middle so it can scan encrypted traffic. It decrypts, inspects, and re-encrypts using **its own CA cert**, which must be **trusted on the client PCs**, or users get certificate errors. This is a very common support issue.
- **UTM / security profiles on FortiGate:** AntiVirus, Web Filter, Application Control, IPS, DNS Filter, Email Filter, DLP.

### 4.8 Proxies, load balancers, WAF 🟠 (the job description lists them, so likely team-relevant)

- **Forward proxy:** sits in front of **clients** and makes requests on their behalf (corporate web filtering).
  - **Explicit:** the browser is configured with the proxy's IP and port.
  - **Transparent:** the proxy intercepts traffic and the client doesn't know.
- **Reverse proxy:** sits in front of **servers**. Clients think they're talking to the server. Used for load balancing, SSL offload, caching, and WAF. **FortiWeb and FortiADC are reverse proxies.**
- **Load balancer / ADC:** spreads requests across a server pool using round-robin, least-connections, etc. It runs **health checks** and handles **persistence (sticky sessions)**.
- **Content-based routing:** sends a request to a different server pool based on L7 content, such as URL path (`/api` → API servers, `/images` → static servers), Host header, cookie, or HTTP header.
- **URL modification / rewriting:** changing the URL or Host header, or redirecting (e.g., HTTP → HTTPS, `/old` → `/new`).
- **WAF (Web Application Firewall):** protects web apps from **SQL injection, XSS (cross-site scripting), CSRF**, and the OWASP Top 10.
- **`X-Forwarded-For` header:** because a proxy hides the client's IP, it adds the real client IP in this header.

### 4.9 TLS/SSL, HTTP/HTTPS, SSH 🟠

**SSL vs TLS:** SSL is old and deprecated. **TLS** is its replacement (1.2 and **1.3** are current). People still say "SSL."

**TLS 1.2 handshake (simplified):**
1. **ClientHello:** supported TLS versions, cipher suites, random, **SNI** (the hostname)
2. **ServerHello:** chosen version and cipher, plus the server's **certificate**
3. **Key exchange** (usually ECDHE) → both sides derive the same **session key**
4. **Finished** messages → encrypted application data flows

**TLS 1.3** is faster (1 round trip) and drops old insecure ciphers.

**Asymmetric vs symmetric encryption:** the handshake uses asymmetric crypto (public/private keys) to **agree on a symmetric key**. Bulk data uses fast symmetric crypto (AES).

**Certificates:**
- Issued by a **CA (Certificate Authority)**. Browsers trust a set of root CAs.
- The **chain** goes server cert → intermediate → root. A **missing intermediate** cert is a classic issue.
- **Common cert errors:** expired, hostname mismatch (CN/SAN), untrusted CA (e.g., SSL inspection CA not installed), clock skew.

**HTTP methods:** GET, POST, PUT, DELETE, HEAD.

**HTTP status codes:**

| Code | Meaning |
|---|---|
| 200 | OK |
| 301 / 302 | Redirect (permanent / temporary) |
| 400 | Bad request |
| 401 | Unauthorized (not authenticated) |
| 403 | **Forbidden** (authenticated but not allowed, or blocked by a WAF) |
| 404 | Not found |
| 500 | Server error |
| 502 | **Bad Gateway**: the proxy/LB couldn't get a valid answer from the backend |
| 503 | Service unavailable |
| 504 | **Gateway Timeout**: the backend didn't answer in time |

502 and 504 are classic proxy and load balancer support cases.

**HTTPS** = HTTP inside TLS, on port 443.

**SSH:** encrypted remote shell on **TCP 22**. It replaces Telnet (23), which is plaintext. Authenticates by password or **key pair**.

### 4.10 VPNs 🟠

**VPN:** an encrypted tunnel over an untrusted network (the internet).

| | **IPsec VPN** | **SSL VPN** |
|---|---|---|
| Layer | L3 (Network) | L4–L7 (over TLS, usually TCP 443) |
| Typical use | **Site-to-site** (office ↔ office); also remote access | **Remote access** for users (laptops) |
| Client | Built into devices / FortiClient | Browser (web mode) or FortiClient (tunnel mode) |
| Firewall-friendliness | Needs UDP 500/4500 + ESP open | Works almost anywhere (443) |

**IPsec basics:**
- **IKE Phase 1:** the two peers authenticate (pre-shared key or certificates) and build a secure management channel (**IKE SA**). There are **Main mode** and **Aggressive mode**.
- **IKE Phase 2 (Quick mode):** negotiates the actual data tunnels (**IPsec SAs**), including which subnets to protect (**selectors / proxy IDs**).
- **ESP** (IP protocol 50) encrypts and authenticates. **AH** (protocol 51) only authenticates and breaks with NAT, so it's rarely used.
- **NAT-T:** when NAT is in the path, IPsec is wrapped in **UDP 4500**.
- **Tunnel mode** encrypts the whole original packet (site-to-site). **Transport mode** encrypts only the payload.

**Common IPsec problems:**
- **Phase 1 fails:** PSK mismatch, mismatched encryption/hash/DH group proposals, wrong peer IP, or UDP 500/4500 blocked.
- **Phase 1 up but Phase 2 fails:** mismatched **subnets/selectors**, or mismatched PFS/proposals.
- **Tunnel up but no traffic:** missing **route** to the remote subnet through the tunnel, missing **firewall policy**, NAT accidentally applied to VPN traffic, or an MTU/fragmentation issue.
- **Tunnel flaps (drops intermittently):** DPD (dead peer detection) timeouts, lifetime mismatch, unstable ISP link.

### 4.11 Packet capture / Wireshark 🟡

- **Why it matters:** the job description says *"packet capture."* A pcap is **ground truth**. It shows what actually went over the wire.
- **Where to capture:** capture on **both sides** of a device (e.g., the FortiGate's inside and outside interfaces). If the packet enters but never leaves, that device dropped it.
- **Useful Wireshark display filters:**
  - `ip.addr == 10.1.1.5`
  - `tcp.port == 443`
  - `dns`
  - `tcp.flags.syn == 1 && tcp.flags.ack == 0` (SYNs only)
  - `tcp.flags.reset == 1` (RSTs)
  - `tcp.analysis.retransmission`
  - `tls.handshake`
  - `arp`
- **What to look for:**
  - SYN with no reply (drop)
  - RST (refused)
  - Many retransmissions (loss or congestion)
  - Duplicate ACKs
  - ICMP "destination unreachable" or "fragmentation needed" (MTU)
  - TLS alert messages
  - DNS responses with NXDOMAIN
- **Linux:** `tcpdump -i eth0 host 10.1.1.5 and port 443 -w cap.pcap`

### 4.12 Operating system commands 🟡

| Task | Windows | Linux / macOS |
|---|---|---|
| Show IP config | `ipconfig /all` | `ip addr` (`ifconfig`) |
| Renew DHCP | `ipconfig /release` + `/renew` | `dhclient -r && dhclient` |
| Flush DNS cache | `ipconfig /flushdns` | `resolvectl flush-caches` (varies) |
| Ping | `ping 8.8.8.8` | `ping 8.8.8.8` |
| Trace the path | `tracert` | `traceroute` / `mtr` |
| DNS lookup | `nslookup google.com` | `dig google.com` / `nslookup` |
| ARP table | `arp -a` | `ip neigh` / `arp -a` |
| Routing table | `route print` | `ip route` / `netstat -rn` |
| Open connections / listening ports | `netstat -ano` | `ss -tulpn` / `netstat -tulpn` |
| Test a TCP port | `Test-NetConnection host -Port 443` (PowerShell) | `nc -zv host 443` / `telnet host 443` / `curl -v https://host` |
| Check a cert | | `openssl s_client -connect host:443 -servername host` |
| Read logs | Event Viewer | `tail -f /var/log/syslog`, `journalctl -u service`, `grep` |

**Linux basics:**
- Navigation and files: `ls`, `cd`, `pwd`, `cat`, `less`, `grep`, `tail -f`
- Permissions: `chmod`, `chown`, `sudo`
- Processes: `ps aux`, `top`, `kill`
- Disk: `df -h`
- Services: `systemctl status/restart <svc>`
- Remote: `ssh user@host`, `scp file user@host:/path`

### 4.13 Authentication 🟡 (in the job description's "Desired" list)

- **Authentication** (who are you?) vs **authorization** (what can you do?) vs **accounting** (what did you do?). Together they're **AAA**.
- **LDAP:** a protocol to query a directory, such as **Active Directory**, to look up users and groups. Port 389, or **636 for LDAPS** (encrypted). Firewalls use it to authenticate VPN users against AD.
- **RADIUS:** a centralized AAA protocol over UDP 1812/1813. Common for VPN and Wi-Fi (802.1X) auth, and often the bridge to **2FA**.
- **Kerberos:** Windows domain authentication based on tickets.
- **SSO (Single Sign-On):** log in once and access many apps.
  - **SAML** (an XML-based **IdP** gives the **SP** an assertion; common for web and VPN SSO with Okta or Azure AD)
  - **OAuth / OpenID Connect**
  - **FSSO:** Fortinet's way of mapping AD logins to IPs so firewall policies can use usernames.
- **2FA / MFA:** something you **know** (password) + something you **have** (token, phone app such as FortiToken, an OTP) + something you **are** (biometric).
- **Common issues:** wrong bind credentials or base DN for LDAP, LDAPS cert errors, shared-secret mismatch on RADIUS, **time drift breaking OTP tokens or Kerberos**, and users not in the right group.

### 4.14 Email security 🟡 (the job description mentions Mail Security Gateways, i.e., FortiMail)

- **SMTP** (25) sends and relays mail between servers. **POP3** (110) and **IMAP** (143) let clients fetch mail.
- **MX record** says which server receives mail for a domain.
- **SPF** (TXT record): lists the IPs allowed to send mail for this domain.
- **DKIM:** a cryptographic signature on the email, verified with a public key in DNS.
- **DMARC:** a policy that says what to do if SPF/DKIM fail (none / quarantine / reject), plus reporting.
- **Gateway functions:** antispam, antivirus, anti-phishing, sandboxing attachments, quarantine, and encryption.
- **Common tickets:** legit mail marked as spam (false positive), mail delayed or queued, SPF failures after adding a new sender (e.g., a marketing tool), open-relay concerns.

### 4.15 FortiGate CLI: bonus points 🟡

You're **not expected** to know these, but mentioning one or two shows initiative.

```
get system status                          # version, serial, mode
get router info routing-table all          # routing table
get system arp                             # ARP table
diagnose sniffer packet any 'host 10.1.1.5 and port 443' 4   # built-in packet capture
diagnose debug flow filter addr 10.1.1.5   # trace how the FortiGate handles a flow
diagnose debug flow trace start 10
diagnose debug enable                      # (diagnose debug disable / reset when done)
diagnose sys session list                  # session table
diagnose vpn ike gateway list              # IPsec tunnel status
diagnose debug application ike -1          # IKE (VPN) negotiation debug
execute ping 8.8.8.8
```

`debug flow` is the go-to tool. It shows **which policy matched**, the **route lookup**, NAT, and **why a packet was denied** (e.g., "Denied by forward policy check (policy 0)" means it hit the implicit deny).

**Free learning:** Fortinet Training Institute (training.fortinet.com). Start the free **NSE 1/2/3 / Fortinet Certified Fundamentals** courses this week. Then you can truthfully say *"I've started Fortinet's training."* Several reports suggest NSE4 matters for this role.

---

## 5. Troubleshooting: the most important skill 🔴

### 5.1 The framework (say this out loud in scenario questions)

1. **Gather info / scope it.**
   - What exactly is broken? Error message?
   - **Who** is affected: one user, a subnet, everyone?
   - **When** did it start? **What changed?** (Firmware upgrade? Config change? New ISP?)
   - Is it constant or intermittent? Can it be reproduced?
2. **Understand the path.** Draw or ask for the topology: source → switch → firewall → internet/server. Get the source IP, destination IP, and port.
3. **Test bottom-up through the OSI model.**
   - **L1:** link lights, interface up?
   - **L2:** right VLAN? ARP resolving?
   - **L3:** IP and gateway correct? `ping` the gateway, then the destination. Is there a route both ways?
   - **L4:** is the port reachable? Firewall policy? Session created?
   - **L7:** DNS resolving? Certificate valid? App or server logs?
4. **Isolate.** Split the path in half. Use **packet captures** on each side of a device to see where the packet disappears.
5. **Form a hypothesis, test ONE change at a time,** and verify.
6. **Fix, then confirm with the customer.** Document the root cause and steps. If it's a bug, **reproduce it in the lab** and escalate to engineering with logs and pcaps.
7. **Communicate** throughout: set expectations and give updates.

> This avoids the **"dartboard troubleshooting"** the ex-TAC commenter warned about.

### 5.2 Practice scenarios (practice answering these out loud)

**Scenario A: "A user behind a FortiGate can't reach a web server. Walk me through it."** (Asked in a 2022 Prague report.)
- Scope: one user or all? Other sites work? By IP or by name?
- Check the PC: `ipconfig`. Does it have a valid IP, or `169.254` (DHCP failure)? Correct gateway and DNS?
- `ping` the gateway → L2/L3 local OK? `nslookup site` → DNS OK?
- `ping` or `tracert` to the server IP. `Test-NetConnection server -Port 443`.
- On the FortiGate:
  - Is there a **policy** allowing source → destination on that port?
  - Policy **order** (is a deny above it)?
  - **Route** to the destination?
  - **NAT** enabled for internet traffic?
  - `diagnose debug flow` to see the verdict.
- Sniffer on ingress and egress interfaces: is the packet arriving? Leaving? Is a reply coming back?
- If the reply never comes: server down, server firewall, or **no return route** on the server side.
- If the TCP handshake works but the page fails: SSL inspection cert issue, web filter block, or IPS block. Check the **logs**.

**Scenario B: "A site-to-site IPsec VPN is down" or "drops intermittently."**
- Down: check Phase 1 status. If it's down, compare **PSK, proposals (encryption/hash/DH), peer IPs, and IKE version**, and check that UDP 500/4500 is reachable. Run the IKE debug.
- Phase 1 up but Phase 2 down: **subnet selectors** mismatch.
- Both up but no traffic: **route + firewall policy** missing, or NAT applied.
- Intermittent: DPD settings, **lifetime mismatch**, ISP packet loss (run a continuous ping), MTU.

**Scenario C: "Internet is slow for everyone."**
- Is it everyone or one site? Speed test from a host directly on the ISP vs behind the firewall.
- FortiGate **CPU / memory / session count**, and whether **conserve mode** is on (memory pressure).
- Interface errors, **duplex mismatch**, link saturation (a top-talkers report).
- Heavy security profiles (proxy-based inspection, SSL deep inspection) on all traffic. Is hardware offload (NP/ASIC) in use?
- DNS slowness can *feel* like slow internet, so check name resolution time.

**Scenario D: "Users get a certificate warning on every HTTPS site after we enabled a new firewall policy."**
→ **SSL deep inspection** was enabled. The FortiGate's CA cert isn't trusted on the clients. Fix: deploy the CA cert via GPO or MDM, or switch to **certificate inspection** (inspects only the SNI/cert) / exempt sites.

**Scenario E: "OSPF neighbors won't come up."** (Plausible given the interviewer's background.)
→ Check that hello/dead timers, area ID, subnet/mask, authentication, and **MTU** match (stuck in ExStart = MTU). Check that the interface isn't passive and that OSPF (protocol 89, multicast) isn't filtered.

**Scenario F: "What happens during an ISP failover?"** (Asked in a 2022 report.)
→ The primary link is detected as dead via **link monitor / health check** (pinging a reliable target). The **default route** switches to the backup ISP: via route distance/priority, or via **SD-WAN** rules on a FortiGate. Existing sessions may break because the **NAT source IP changes**. When the primary returns, traffic fails back. Mention that you'd verify with the routing table and logs.

**Scenario G: "You don't know the answer / the issue can't be reproduced."**
→ Be honest. Gather more data (debug logs, pcaps, timestamps when it occurs). Check the **knowledge base and release notes** for known bugs. Try to reproduce in the lab with the same firmware and config. Escalate with a clean summary. Keep the customer updated.

**Saying "I don't know" well:**
> *"I haven't worked with that directly, but here's how I'd reason about it…"* or *"I'm not sure off the top of my head. I'd verify in the docs or lab before telling a customer."*

Never bluff. Interviewers drill down with follow-up questions specifically to find bluffing.

---

## 6. Behavioral / customer questions 🔴

### 6.1 Your 2-minute "Tell me about yourself"

Fill this in tonight:

1. **Present:** *"I'm a ___ with a background in ___ (Engineering degree in ___)."*
2. **Relevant past:** 1–2 examples of networking, troubleshooting, or support work: school labs, a homelab, an IT help desk, projects, CCNA studying, LeetCode/programming.
3. **Why this role:** *"I like solving puzzles methodically, I enjoy helping people, and I want to go deep on networking and security. TAC is the fastest way to learn real-world networks."*
4. **Why Fortinet:** *"Fortinet is a leader in network security. You're headquartered in Sunnyvale. The breadth of the Security Fabric means I'd learn firewalls, VPN, email, and web security in one place. I've already started Fortinet's NSE training."*

### 6.2 STAR method

Use **S**ituation → **T**ask → **A**ction (most detail; say "**I**," not "we") → **R**esult (numbers if possible, plus what you learned).

### 6.3 Prepare 4–5 stories. Each can cover several questions.

| Story | Covers these questions |
|---|---|
| **1. A hard technical problem you debugged** (network, code, homelab, school project) | "Tough problem you solved," "walk me through how you troubleshoot" |
| **2. Helping a frustrated or non-technical person** | "Frustrated customer," "explain something technical to a non-technical person" |
| **3. Learning something new fast** | "Can you learn our products from zero?", "how do you stay current?" |
| **4. Juggling multiple priorities or deadlines** | "Multiple escalations at once," "working under pressure" |
| **5. A mistake or failure** | "Tell me about a time you were wrong," "what would you do differently?" |

### 6.4 Likely behavioral questions + answer angles

- **"How do you handle an angry customer?"**
  1. Stay calm. **Listen** fully without interrupting.
  2. **Acknowledge and empathize:** *"I understand this outage is affecting your business."*
  3. **Own it:** *"I'll stay on this with you."*
  4. **Set expectations:** next steps and when you'll update them.
  5. **Follow through.** Keep the focus on the technical facts, not the emotion.
- **"Customer says it's our product's fault but it's their config."**
  → Show them politely with **evidence** (logs, pcap, debug output). Don't blame. Frame it as *"here's what we found and here's the fix."*
- **"How do you prioritize multiple cases?"**
  → By **severity/priority** (P1 = production down first), SLA, and business impact. Communicate delays proactively. Ask the team for help when needed.
- **"Explain a VPN (or a firewall) to a non-technical person."**
  → *"A VPN is a private, locked tunnel through the public internet, so your data travels as if you were in the office."* Practice simple analogies.
- **"Why support and not network engineering?"**
  → You see far more varied networks and problems. It sharpens troubleshooting. You learn the product deeply. You like helping people.
- **"Are you okay with shifts, on-call, or weekends?"**
  → TAC can involve shifts or on-call for P1 cases. Know your honest answer beforehand.
- **"Hybrid in Sunnyvale: how often can you come in?"**
  → Know your answer. One US TAC posting mentioned four office days a week.
- **"Where do you see yourself in 2–3 years?"**
  → Growing into a senior TAC / escalation engineer, earning NSE4/NSE7 and CCNP, eventually a product specialist.

---

## 7. Questions to ask Rakesh (pick 3–4)

1. *"Which product lines does this team support: FortiGate, or more FortiWeb, FortiADC, FortiMail, or cloud?"*
2. *"What does a typical day or week look like? Mostly phone, remote sessions, or tickets? What's a typical case load?"*
3. *"What does onboarding and training look like for a new engineer? Do people get NSE4 early?"*
4. *"What separates engineers who do really well on your team in the first 6 months?"*
5. *"How does the team work with engineering when an issue turns out to be a bug?"*
6. *"Is there a shift rotation or on-call?"*
7. *"What are the next steps in the interview process?"* (Always ask this one.)

---

## 8. Logistics checklist

- [ ] **Accept the calendar invite with a response**, as the recruiter asked.
- [ ] Test **Microsoft Teams** (desktop app or browser), camera, and mic **the day before**.
- [ ] **Camera ON**, good lighting, plain background, business-casual top.
- [ ] Join **5 minutes early**. Keep the meeting ID and passcode from the email handy.
- [ ] **Don't read from notes or look down a lot.** In one Dec 2024 report, an interviewer **accused a candidate of using ChatGPT** for looking at the bottom of the screen and ended the interview. Keep notes minimal and glance at them openly. If you think, say *"let me think for a second"* and look at the camera.
- [ ] Have **paper and a pen** visible. If you sketch a topology, say so.
- [ ] Have your **resume** open, and know every line on it. They'll ask about anything listed.
- [ ] Know your answers: **work authorization** (no sponsorship required), **hybrid/onsite** availability, start date. If salary comes up: the posted range is **$68K–$84K base** + equity; it's usually fine to say you're flexible within the posted range.
- [ ] Send a short **thank-you email** to the recruiter (Joey) within 24 hours.

---

## 9. Night-before cheat sheet (read 10 minutes before)

- **OSI:** Physical, Data Link (MAC, switch, ARP, VLAN, STP), Network (IP, router, OSPF/BGP), Transport (TCP/UDP, ports), Session, Presentation (TLS-ish), Application (HTTP, DNS, SMTP)
- **TCP handshake:** SYN → SYN-ACK → ACK. No reply = drop. RST = closed or rejected.
- **Ports:** 22 SSH, 25 SMTP, 53 DNS, 67/68 DHCP, 80/443 HTTP(S), 179 BGP, 389/636 LDAP(S), 500/4500 IPsec, 1812 RADIUS, 3389 RDP
- **DHCP:** DORA. **APIPA 169.254.x.x** = DHCP failed.
- **ARP:** IP → MAC, broadcast request.
- **Subnet = L3 IP range. VLAN = L2 broadcast domain.** You need a router to go between them.
- **Router:** longest prefix match. Default route 0.0.0.0/0. Check the **return path**.
- **OSPF:** link-state, Area 0, cost, DR/BDR, stuck in ExStart = MTU. **BGP:** TCP 179, AS path, stuck in Active = TCP/peer config.
- **Stateful firewall:** session table, top-down first match, implicit deny.
- **IPsec:** Phase 1 (IKE: auth, proposals) → Phase 2 (selectors/subnets) → then route + policy. **SSL VPN:** TLS on 443, remote users.
- **SSL inspection:** the FortiGate CA must be trusted on clients, or users get cert errors.
- **Reverse proxy / WAF / ADC:** in front of servers. 502 = bad backend reply. 504 = backend timeout.
- **Troubleshoot:** scope → path → bottom-up → isolate with pcaps → one change at a time → verify → document.
- **Customer:** listen → empathize → own it → set expectations → follow up.
- **Honesty > bluffing:** *"I'm not sure, but here's how I'd find out."*

---

## Sources

- Glassdoor: Fortinet Technical Support Engineer interviews (58 reviews; process, questions, difficulty 3.2/5): https://www.glassdoor.com/Interview/Fortinet-Technical-Support-Engineer-Interview-Questions-EI_IE23128.0,8_KO9,35.htm
- Glassdoor: TSE I page 2 (Prague FortiGate case-study, Vancouver CCNA-style list, Sunrise FL topology questions): https://www.glassdoor.com/Interview/Fortinet-Technical-Support-Engineer-I-Interview-Questions-EI_IE23128.0,8_KO9,37_IP2.htm
- Glassdoor SG: TSE (Plano "manager round = customer behavior", Ottawa OSI / webcam incident): https://www.glassdoor.sg/Interview/Fortinet-Technical-Support-Engineer-Interview-Questions-EI_IE23128.0,8_KO9,35_IP2.htm
- Glassdoor: Technical Support Specialist (manager technical screen, ISP failover, life of a packet): https://www.glassdoor.com.au/Interview/Fortinet-Technical-Support-Specialist-Interview-Questions-EI_IE23128.0,8_KO9,37.htm
- Glassdoor: TAC Engineer: https://www.glassdoor.com/Interview/Fortinet-TAC-Engineer-Interview-Questions-EI_IE23128.0,8_KO9,21.htm
- Reddit r/fortinet: "TAC technical interview – need advice" (ex-TAC troubleshooting-mindset advice): https://www.reddit.com/r/fortinet/comments/ns6rpi/tac_technical_interview_need_advice/
- Reddit r/fortinet: Sept 2026 support-role process (NSE4, closed-book test): https://www.reddit.com/r/fortinet/comments/1wboee7/anyone_taken_fortinets_onsite_closedbook_test/
- Reddit r/fortinet: "Technical Support Engineer 1 at Fortinet" (most TAC calls are FortiGate; NSE4): https://www.reddit.com/r/fortinet/comments/ddy6ud/technical_support_engineer_1_at_fortinet/
- techinterview.org: Fortinet Interview Guide 2026 (TAC prep priorities, subnet vs VLAN): https://www.techinterview.org/companies/fortinet-interview-guide/
- Taro: TAC Engineer experiences (HR → technical → management; routing/VPN; auth/TCP-IP): https://www.jointaro.com/interviews/companies/fortinet/experiences/tac-engineer-new-york-new-york-august-1-2021-accepted-offer-positive-40fe410b/
- CleverPrep: Fortinet TSE question patterns (VPN drops, HA, flow vs proxy, behavioral): https://www.cleverprep.com/companies/fortinet/technical-support-engineer
- Public LinkedIn: Rakesh Goyal, Principal Engineer at Fortinet (Cisco system test background; assumed same person): https://linkedin.com/in/rakesh-goyal-7a94134
