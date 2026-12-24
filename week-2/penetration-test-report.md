# Penetration Test Report — Metasploitable 2

**Prepared by:** Harshit Gupta
**Engagement type:** Internal network penetration test (home lab)
**Target:** `192.168.56.101` (Metasploitable 2) — isolated host-only lab network
**Test dates:** 11–25 December 2026
**Classification:** Lab / educational

---

## 1. Executive Summary

A penetration test was performed against a single Linux host to assess its exposure to network-based attack. The host was found to be **critically vulnerable**: full administrative (`root`) control was achieved through **four independent paths**, three of which required no valid credentials and no user interaction.

The host runs an end-of-life operating system (Ubuntu 8.04, kernel 2.6.24) exposing 23 network services, many of them outdated or insecure by design. In a real environment, a single such host on a corporate network would allow an attacker to seize control, steal all data, harvest credentials, and pivot to other systems within minutes.

**Overall risk rating: 🔴 Critical.** The host should be isolated and rebuilt on a supported, hardened platform.

### Findings at a glance

| # | Finding | Severity | Access gained | Auth required |
|---|---|---|---|---|
| 1 | vsftpd 2.3.4 backdoor (CVE-2011-2523) | 🔴 Critical | root | None |
| 2 | Samba command injection (CVE-2007-2447) | 🔴 Critical | root | None |
| 3 | Privilege escalation via SUID nmap | 🟠 High | daemon → root | Local foothold |
| 4 | Weak / default credentials (`msfadmin:msfadmin`) | 🟠 High | sudo user | None |

Full technical detail for each is in the linked finding reports in this folder.

---

## 2. Scope & Objectives

- **In scope:** the single host `192.168.56.101` on the isolated lab network.
- **Objective:** identify network-exposed vulnerabilities and demonstrate realistic impact (gaining and escalating access).
- **Rules of engagement:** testing performed only against an owned machine on a segmented, internet-isolated network. No third-party systems were touched.

## 3. Methodology

The engagement followed a standard penetration-testing workflow:

1. **Reconnaissance & scanning** — host discovery and full service/version enumeration (Nmap).
2. **Vulnerability analysis** — mapping discovered service versions to known vulnerabilities (CVEs).
3. **Exploitation** — confirming vulnerabilities by gaining access, both manually and with tooling (Metasploit, Hydra).
4. **Post-exploitation & privilege escalation** — enumerating a foothold and escalating to root.
5. **Reporting** — documenting findings, impact, evidence, and remediation.

## 4. Reconnaissance Findings

An initial `nmap -sV` scan revealed **23 open TCP ports** — an unusually large attack surface. Notable services:

| Port | Service | Version | Note |
|---|---|---|---|
| 21 | FTP | vsftpd 2.3.4 | Backdoored release → Finding 1 |
| 22 | SSH | OpenSSH 4.7p1 | Obsolete; weak crypto |
| 23 | Telnet | Linux telnetd | Cleartext → Finding 4 |
| 139/445 | SMB | Samba 3.x | Command injection → Finding 2 |
| 1524 | bindshell | root shell | Open root shell, no auth |
| 3306 | MySQL | 5.0.51a | Outdated |

(Full port table in `day-1/day-1.md`.)

## 5. Attack Narrative

This shows how the findings combine into a realistic compromise:

1. **Foothold without credentials.** The attacker scans the host, identifies `vsftpd 2.3.4`, and triggers its backdoor (Finding 1) — instant root. Independently, the Samba service (Finding 2) offers the same outcome via command injection.
2. **The realistic path.** Where instant root isn't available, the attacker lands as a low-privilege user (e.g. via the distcc service, landing as `daemon`), **enumerates** the system, discovers that `/usr/bin/nmap` is incorrectly set SUID root, and abuses it to escalate to root (Finding 3).
3. **The quiet path.** Alternatively, the attacker simply guesses the default password `msfadmin:msfadmin` (Finding 4) and logs in through FTP/SSH with `sudo` rights — no exploit, no noise beyond a short burst of failed logins.
4. **Total control.** By any path, the attacker reaches root, reads `/etc/shadow` to harvest all password hashes for offline cracking, and is positioned to install persistence and pivot across the network.

**Key insight:** defence is only as strong as the weakest path. This host has four, so fixing any one of them changes nothing.

## 6. Risk Assessment

| Factor | Assessment |
|---|---|
| Ease of exploitation | Trivial — public exploits and default creds |
| Authentication barrier | None for 3 of 4 paths |
| Impact | Full system compromise (root) |
| Detectability | Low for the exploits; the credential attack is detectable as a brute-force pattern |
| Business impact (if real) | Complete loss of confidentiality, integrity, availability; likely network-wide pivot |

## 7. Recommendations (prioritised)

**Immediate**
1. Isolate the host from any production network; treat it as compromised.
2. Rebuild on a **supported, patched OS** — the current OS and kernel are end-of-life and carry far more vulnerabilities than those exploited here.

**Service hardening**
3. Remove or replace backdoored/outdated software (vsftpd 2.3.4, Samba 3.0.x).
4. Disable unnecessary services — reduce the 23-port attack surface to only what is required.
5. Disable cleartext protocols (Telnet, plain FTP); use SSH with modern ciphers and key-based auth.

**Access control**
6. Enforce strong, unique passwords; remove all defaults; add MFA on remote access.
7. Audit and remove unnecessary SUID binaries (`find / -perm -4000`); apply least privilege.

**Detection**
8. Deploy monitoring to alert on brute-force attempts, unexpected listeners, and interactive use of SUID binaries. (A basic brute-force detector built during this project is in `python/log-analyzer`.)

## 8. Conclusion

Every objective was achieved: the host was fully compromised through four independent vulnerability classes — a planted backdoor, a command-injection flaw, a privilege-escalation misconfiguration, and weak credentials. Together they illustrate that security is a chain, and that patching, least privilege, strong authentication, and monitoring must all hold for a system to be defensible.

## Appendix — Detailed Findings

- [Finding 1 — vsftpd 2.3.4 backdoor](day-5/vsftpd-234-backdoor.md)
- [Finding 2 — Samba command injection](day-6/samba-usermap-injection.md)
- [Finding 3 — Privilege escalation via SUID nmap](day-7/privilege-escalation-suid-nmap.md)
- [Finding 4 — Weak / default credentials](day-8/weak-credentials-bruteforce.md)

**Tools used:** Nmap, Metasploit Framework, Hydra, netcat, Wireshark, Kali Linux.
