# Day 1 – Building My Home Lab & First Reconnaissance

**Date:** 11 December 2026
**Goal:** Build an isolated hacking lab and map the attack surface of a vulnerable target.

---

## 🧪 Lab setup

| Role | Machine | Network | IP |
|---|---|---|---|
| Attacker | Kali Linux | NAT (internet) + Host-only (lab) | — |
| Target | Metasploitable 2 | Host-only **only** | `192.168.56.101` |

- **Host:** HP Victus (i5 13th gen, 16 GB RAM)
- **Hypervisor:** VirtualBox
- **Why host-only?** Metasploitable is deliberately vulnerable. Keeping it on an isolated host-only network means nothing on the internet can reach it, which is the same principle as network segmentation in real companies.

![Metasploitable ifconfig](day1-ifconfig.jpg)
*Target IP confirmed on `eth0`: 192.168.56.101, inside the host-only network (192.168.56.0/24).*

---

## 🔍 Reconnaissance

**1. Connectivity check**
```bash
ping -c 4 192.168.56.101
```
Result: 4/4 packets received, 0% loss, about 1 ms latency. Attacker and target can talk.

**2. Service and version scan**
```bash
nmap -sV 192.168.56.101
```

![Nmap scan results](day1-nmap.jpg)

**Result:** 23 open TCP ports out of the 1,000 most common ports scanned. That's a huge attack surface; a well-configured server usually exposes only a handful.

---

## 🗺️ Attack surface map

Initial research on each discovered service. Everything is to be verified and tested in Week 2.

| Port | Service | Version | Initial findings |
|---|---|---|---|
| 21 | FTP | vsftpd 2.3.4 | 🔴 This release was distributed with a malicious backdoor (CVE-2011-2523) |
| 22 | SSH | OpenSSH 4.7p1 Debian | 🟠 Very old; Debian builds of this era affected by weak, predictable keys (CVE-2008-0166) |
| 23 | Telnet | Linux telnetd | 🟠 Sends logins in cleartext, so credentials can be sniffed |
| 25 | SMTP | Postfix | 🟡 Check for user enumeration (VRFY/EXPN commands) |
| 53 | DNS | ISC BIND 9.4.2 | 🟠 Old version; DNS cache poisoning era (CVE-2008-1447) |
| 80 | HTTP | Apache 2.2.8 (DAV/2) | 🟠 Outdated; hosts vulnerable web apps; WebDAV enabled |
| 111 | rpcbind | RPC v2 | 🟡 Reveals RPC services such as NFS |
| 139/445 | SMB | Samba 3.x–4.x | 🔴 Exact version to confirm; Samba 3.0.20 has a remote command execution flaw (CVE-2007-2447) |
| 512–514 | rexec / rlogin / rsh | — | 🔴 Legacy "r-services" built on trust, not passwords |
| 1099 | Java RMI | GNU Classpath grmiregistry | 🟠 Misconfigured RMI registries can allow remote code loading |
| 1524 | bindshell | "Metasploitable root shell" | 🔴 An open root shell with **no authentication** |
| 2049 | NFS | v2–4 | 🟠 Check which folders are shared and with whom |
| 2121 | FTP | ProFTPD 1.3.1 | 🟡 Outdated; check for weak credentials |
| 3306 | MySQL | 5.0.51a | 🟠 Check for weak or blank root password |
| 5432 | PostgreSQL | 8.3.0–8.3.7 | 🟠 Check for default credentials |
| 5900 | VNC | protocol 3.3 | 🟠 Remote desktop; check for weak password |
| 6000 | X11 | access denied | 🟢 Access control in place |
| 6667 | IRC | UnrealIRCd | 🔴 Some UnrealIRCd 3.2.8.1 downloads were backdoored (CVE-2010-2075) |
| 8009 | AJP13 | Apache Jserv 1.3 | 🟡 Tomcat connector; review exposure |
| 8180 | HTTP | Apache Tomcat/Coyote 1.1 | 🟠 Check the Tomcat Manager for default credentials |

🔴 Critical · 🟠 High · 🟡 Medium · 🟢 Low/none

---

## 📝 Observations

- Setup went smoothly; I already had a Kali VM, so I only needed to import Metasploitable and configure the host-only network.
- **Timezone mismatch:** Nmap timestamped my scan as `-0600` (US Central), while I'm in India (`+0530`). My Kali VM's timezone is misconfigured. Correct, consistent time matters in security because logs from different machines are matched by timestamp during investigations.
- 977 of 1,000 scanned ports were closed (they replied with "reset"), and only 23 were open, but those 23 include several critical services.
- Port 1524 surprised me: it's an open root shell with no password, which is the worst possible exposure.
---

## 📚 What I learned

- **Virtualization:** running attacker and target machines safely on one laptop, with snapshots to roll back mistakes.
- **Network segmentation:** NAT vs host-only networks, and why vulnerable systems must be isolated.
- **ICMP/ping:** checking basic connectivity between hosts.
- **Port scanning:** how Nmap finds open ports through the TCP handshake (SYN → SYN-ACK = open, RST = closed).
- **Service and version detection:** `-sV` reads service banners to identify exact software versions.
- **Attack surface thinking:** the chain *open port → service → version → known CVE → possible entry point*, which attackers and defenders both follow.

---

## ⏭️ Next steps

- Day 2: Python basics → build my own port scanner and compare it with Nmap
- Week 2: Verify and exploit the critical findings above, then write a professional pentest report
