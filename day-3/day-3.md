# Day 3 – Full Connect Scan vs SYN Scan in Wireshark

**Date:** 13 December 2026
**Goal:** Watch my own Python port scanner and Nmap's SYN scan at packet level, and learn how a defender can tell them apart.

---

## 🧪 Setup

| Role | Machine | IP |
|---|---|---|
| Attacker | Kali Linux | `192.168.56.102` |
| Target | Metasploitable 2 | `192.168.56.101` |

- Capture interface: `eth1` (isolated host-only lab network)
- Display filter: `ip.addr == 192.168.56.101 && tcp.port == 21`
- Scans compared, both against port 21 (FTP):
  1. My own Python scanner ([port-scanner.py](../day-2/python/port-scanner.py)), which uses `socket.connect_ex()`
  2. `sudo nmap -sS -p 21 192.168.56.101`

![Wireshark capture: my scanner vs Nmap SYN scan](day3-wireshark.png)

📁 Full capture: [scanner-vs-nmap.pcapng](scanner-vs-nmap.pcapng) (opens in Wireshark)

---

## 🔍 What the packets show

### My Python scanner: full TCP connect (packets 48–55)
| # | Direction | Packet | Meaning |
|---|---|---|---|
| 48 | Kali → Target | `SYN` | "Hello?" |
| 49 | Target → Kali | `SYN, ACK` | "Port open, I'm here" |
| 50 | Kali → Target | `ACK` | Handshake complete: **full connection** |
| 51 | Kali → Target | `FIN, ACK` | `s.close()` hangs up |
| 52 | Target → Kali | `220 (vsFTPd 2.3.4)` | The service sends its **banner** (name and version) |
| 53–55 | both | `500 OOPS` / `RST` | Server errors because the client left without sending anything; connection reset |

### Nmap SYN scan: half-open (packets 67–69)
| # | Direction | Packet | Meaning |
|---|---|---|---|
| 67 | Kali → Target | `SYN` (`Win=1024`) | "Hello?" |
| 68 | Target → Kali | `SYN, ACK` | "Port open" |
| 69 | Kali → Target | `RST` | Nmap tears it down: **no connection, no banner** |

---

## 💡 Key findings

1. **The difference is one packet.** My scanner sends the final `ACK` and completes the handshake. Nmap `-sS` replies to the `SYN, ACK` with `RST`, so a connection never forms.
2. **Banner grabbing seen live.** Completing the connection made the FTP service announce `vsFTPd 2.3.4`. This is how service/version detection (`nmap -sV`) works.
3. **Nmap's SYN has a fingerprint.** My scanner's SYN looks like a normal Linux connection (`Win=64240` with SACK, timestamps and window scaling). Nmap's SYN has `Win=1024` and almost no TCP options, a pattern real operating systems don't produce, so IDS rules can detect it.

---

## 🛡️ Questions & answers (analyst view)

**1. Which packet does my scanner send that Nmap `-sS` doesn't?**
The final `ACK` of the three-way handshake. Nmap sends `RST` instead, so the connection is never completed.

**2. Why would an attacker prefer a half-open scan?**
To be less noticeable. Because the handshake never completes, the application (here the FTP server) never accepts a connection and never writes a log entry, unlike my scanner, which triggered a banner and a `500 OOPS` error. It is also faster and doesn't disturb services. However, it only hides from **application logs**, not from **network monitoring**: Wireshark or an IDS still sees every packet.

**3. What would make a SOC analyst suspect a port scan?**
- **Volume pattern (strongest signal):** one source IP sending SYNs to many different ports in a short time, with many `RST`s and almost no real data exchanged
- **Packet fingerprints:** for example, SYNs with `Win=1024` and no TCP options, typical of Nmap
- **Service errors in logs:** repeated short connections that leave without sending anything (like the `500 OOPS` responses), typical of scanners and banner grabbers

---

## 📚 What I learned
- Reading a TCP conversation packet by packet in Wireshark
- Capture filters vs display filters
- Full connect scan vs SYN (half-open) scan, and the trade-offs between them
- How banner grabbing reveals service versions
- How packet-level fingerprints let defenders detect "stealthy" scans

## ⏭️ Next
Build my own packet sniffer with Scapy that detects port scans automatically.
