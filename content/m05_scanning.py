from qb import *
mod("m05")

topic("Scanning concepts")
X(1, "Match the scanning type to its goal.",
  [("Network scanning", "Find live hosts on a network"), ("Port scanning", "Find open ports/services on a host"),
   ("Vulnerability scanning", "Find known weaknesses in discovered services")],
  "These are the three scanning types in the CEH methodology, done in this order.")
O(1, "Order a typical scanning workflow.",
  ["Check for live systems", "Discover open ports", "Identify services and versions", "Fingerprint the OS",
   "Scan for vulnerabilities", "Map the network / draw diagrams"],
  "Each step narrows the focus for the next one.")
M(1, "Nmap stands for:", ["Network Mapper", "Network Manager", "Node Map", "New Map"], 0,
  "Created by Gordon Lyon (Fyodor). Zenmap is its GUI.")
M(1, "By default (no -p), Nmap scans:", ["The 1,000 most common ports", "All 65,535 ports", "Only port 80", "Only UDP ports"], 0,
  "Use -p- for all TCP ports, or --top-ports N to choose.")
M(2, "When run as root/administrator with no scan type, Nmap's default TCP scan is:", ["SYN scan (-sS)", "Connect scan (-sT)", "UDP scan (-sU)", "Xmas scan (-sX)"], 0,
  "Without raw-socket privileges it falls back to a connect scan (-sT).")

topic("Nmap scan types")
X(1, "Match the Nmap option to the scan type.",
  [("-sS", "TCP SYN (half-open) scan"), ("-sT", "TCP connect scan"), ("-sU", "UDP scan"),
   ("-sA", "ACK scan (firewall rule mapping)"), ("-sn", "Host discovery only, no port scan")],
  "Knowing these flags by heart is expected in practicals and viva.")
X(2, "Match the stealth scan to the flags it sets.",
  [("-sN (NULL)", "No flags set"), ("-sF (FIN)", "Only FIN"), ("-sX (Xmas)", "FIN, PSH and URG")],
  "Per RFC 793, closed ports reply RST to these; open ports stay silent. Windows replies RST to all, so they don't work against it.")
M(2, "Why is the SYN scan called 'half-open'?",
  ["It sends SYN, reads the SYN/ACK, then sends RST instead of completing the handshake",
   "It only scans half the ports", "It uses half the bandwidth", "It opens only UDP ports"], 0,
  "Not completing the handshake makes it faster and less likely to be logged by the application.")
M(2, "Which scan completes the full three-way handshake and is more likely to be logged?", ["-sT connect scan", "-sS SYN scan", "-sN NULL scan", "-sA ACK scan"], 0,
  "Connect scans use the OS connect() call, so applications see full connections.")
M(2, "An ACK scan (-sA) is mainly used to:", ["Map firewall rules: filtered vs unfiltered", "Find open ports reliably", "Detect OS versions", "Brute-force logins"], 0,
  "ACK scans can't tell open from closed; they show whether a firewall is stateful/filtering.")
M(3, "Why are NULL/FIN/Xmas scans unreliable against Windows targets?",
  ["Windows replies with RST to these probes for both open and closed ports", "Windows blocks all TCP",
   "They only work over UDP", "Windows doesn't use ports"], 0,
  "Windows doesn't follow that part of RFC 793, so all ports look closed.")
M(2, "Why is UDP scanning slower and less accurate than TCP scanning?",
  ["Open UDP ports often don't reply, and ICMP unreachable messages are rate-limited", "UDP is encrypted",
   "Nmap doesn't support UDP", "UDP has more ports"], 0,
  "Results are often 'open|filtered'. Use -sU with --top-ports to keep it practical.")
M(3, "The idle/zombie scan (-sI) is special because:",
  ["It uses another host's predictable IP ID to scan without sending packets from your own IP", "It scans while the target is idle",
   "It scans only idle ports", "It crashes the target"], 0,
  "It's the stealthiest scan, relying on a 'zombie' with incremental IP IDs.")
X(2, "Match Nmap's port state to its meaning.",
  [("open", "An application is accepting connections"), ("closed", "Reachable but no application listening"),
   ("filtered", "Probes blocked, so state unknown"), ("open|filtered", "No response; can't tell which")],
  "Nmap has six states; unfiltered and closed|filtered are the other two.")

topic("Nmap options")
X(1, "Match the Nmap option to its function.",
  [("-sV", "Service/version detection"), ("-O", "OS detection"), ("-A", "Aggressive: OS, version, scripts, traceroute"),
   ("-p-", "Scan all 65535 ports"), ("-Pn", "Skip host discovery; treat host as up")],
  "-A is noisy; use it when stealth isn't required.")
X(2, "Match the timing template.",
  [("-T0", "Paranoid (IDS evasion, very slow)"), ("-T3", "Normal (default)"), ("-T4", "Aggressive (fast, reliable networks)"),
   ("-T5", "Insane (may miss results)")],
  "-T4 is the common choice in labs and CTFs.")
X(2, "Match the output option.",
  [("-oN", "Normal text output"), ("-oX", "XML output"), ("-oG", "Grepable output"), ("-oA", "All three formats at once")],
  "Always save output; it's your evidence for the report.")
T(1, "Type the Nmap command for a SYN scan of 10.10.10.5.", ["nmap -sS 10.10.10.5", "sudo nmap -sS 10.10.10.5"],
  "Requires root for raw packets.", hint="nmap -s? <ip>")
T(1, "Type the Nmap command to detect service versions on 10.10.10.5.", ["nmap -sV 10.10.10.5", "sudo nmap -sV 10.10.10.5"],
  "Version detection probes services to identify product and version.")
T(1, "Type the Nmap command to scan ALL TCP ports of 10.10.10.5.", ["nmap -p- 10.10.10.5", "sudo nmap -p- 10.10.10.5", "nmap -p 1-65535 10.10.10.5", "nmap -p1-65535 10.10.10.5"],
  "Services on high ports (e.g. 8443, 50000) are missed by default scans.")
T(1, "Type the Nmap command for OS detection on 10.10.10.5.", ["nmap -O 10.10.10.5", "sudo nmap -O 10.10.10.5"],
  "OS detection needs at least one open and one closed port for best accuracy.")
T(1, "Type the Nmap command to discover live hosts in 192.168.1.0/24 without port scanning.", ["nmap -sn 192.168.1.0/24", "sudo nmap -sn 192.168.1.0/24"],
  "-sn (formerly -sP) is a ping sweep.")
T(2, "Type the Nmap command to scan ports 22, 80 and 443 on 10.10.10.5.", ["nmap -p 22,80,443 10.10.10.5", "nmap -p22,80,443 10.10.10.5", "sudo nmap -p 22,80,443 10.10.10.5"],
  "Comma-separate specific ports; use a dash for ranges.")
T(2, "Type the Nmap command to scan the top 100 UDP ports of 10.10.10.5.", ["nmap -sU --top-ports 100 10.10.10.5", "sudo nmap -sU --top-ports 100 10.10.10.5", "nmap --top-ports 100 -sU 10.10.10.5", "sudo nmap --top-ports 100 -sU 10.10.10.5"],
  "Limiting UDP ports keeps the scan time reasonable.")
T(2, "Type an Nmap command that skips ping and does version detection on 10.10.10.5 (the host blocks ICMP).", ["nmap -Pn -sV 10.10.10.5", "nmap -sV -Pn 10.10.10.5", "sudo nmap -Pn -sV 10.10.10.5", "sudo nmap -sV -Pn 10.10.10.5"],
  "-Pn treats the host as up, which is essential when ping is blocked.")
T(2, "Type the Nmap command to save results of a version scan of 10.10.10.5 in all formats with basename 'scan'.", ["nmap -sV -oA scan 10.10.10.5", "nmap -sV 10.10.10.5 -oA scan", "sudo nmap -sV -oA scan 10.10.10.5", "sudo nmap -sV 10.10.10.5 -oA scan"],
  "Creates scan.nmap, scan.xml and scan.gnmap.")
T(2, "Type the Nmap command to run default scripts and version detection on 10.10.10.5.", ["nmap -sC -sV 10.10.10.5", "nmap -sV -sC 10.10.10.5", "nmap -sCV 10.10.10.5", "sudo nmap -sC -sV 10.10.10.5", "sudo nmap -sCV 10.10.10.5"],
  "-sC = --script=default. This is the most common first scan in labs.")
M(2, "Which file can Nmap read a list of targets from?", ["-iL targets.txt", "-oL targets.txt", "-f targets.txt", "-T targets.txt"], 0,
  "-iL = input list. Useful for large scopes.")
M(2, "The --exclude option is important for:", ["Making sure out-of-scope hosts are not scanned", "Speeding up", "Hiding your IP", "OS detection"], 0,
  "Scope discipline: exclude anything the client listed as out of scope.")

topic("NSE scripts")
M(1, "The Nmap Scripting Engine (NSE) is written in:", ["Lua", "Python", "Ruby", "Bash"], 0,
  "Scripts live in /usr/share/nmap/scripts and are grouped into categories.")
MS(2, "Which are real NSE script categories? (Select all)", ["vuln", "safe", "brute", "exploitme"], [0, 1, 2],
  "Others include default, discovery, auth, intrusive and malware.")
T(2, "Type the Nmap command to run the 'vuln' script category against 10.10.10.5.", ["nmap --script vuln 10.10.10.5", "nmap --script=vuln 10.10.10.5", "sudo nmap --script vuln 10.10.10.5", "sudo nmap --script=vuln 10.10.10.5"],
  "vuln scripts check for known issues like MS17-010. Some are intrusive, so use them within RoE.")
M(2, "Which NSE script checks for the EternalBlue vulnerability?", ["smb-vuln-ms17-010", "http-title", "ssh-hostkey", "dns-brute"], 0,
  "MS17-010 was exploited by WannaCry in 2017.")
M(2, "The NSE script http-enum is used to:", ["Enumerate common web directories and applications", "Brute-force SSH", "Check DNS", "Find SMB shares"], 0,
  "It's a quick way to spot /admin, /phpmyadmin and similar paths.")
M(2, "The NSE script ftp-anon checks whether:", ["An FTP server allows anonymous login", "FTP uses TLS", "FTP is on port 21", "FTP is vulnerable to SQLi"], 0,
  "Anonymous FTP with write access can be serious.")

topic("Reading Nmap output")
OUT(1, "Which services are exposed on this host?",
"""PORT     STATE  SERVICE VERSION
22/tcp   open   ssh     OpenSSH 7.2p2 Ubuntu
80/tcp   open   http    Apache httpd 2.4.18
3306/tcp closed mysql""",
  ["SSH and HTTP are open; MySQL is closed", "All three are open", "Only MySQL is open", "Nothing is open"], 0,
  "'closed' means reachable but nothing listening. Both open versions are old, so check them for CVEs.")
OUT(2, "What does this result most likely mean?",
"""PORT    STATE    SERVICE
445/tcp filtered microsoft-ds""",
  ["A firewall is blocking probes to port 445", "SMB is open and vulnerable", "The host is down", "Port 445 is closed with nothing listening"], 0,
  "'filtered' = Nmap can't determine the state because packets are being dropped.")
OUT(2, "What should a tester investigate first?",
"""21/tcp open ftp vsftpd 2.3.4
| ftp-anon: Anonymous FTP login allowed (FTP code 230)""",
  ["vsftpd 2.3.4 (known backdoored version) and anonymous FTP access", "Nothing; FTP is safe",
   "Only the port number", "The OS version"], 0,
  "vsftpd 2.3.4 shipped with a famous backdoor (CVE-2011-2523), a classic Metasploitable target.")
OUT(2, "What does this OS detection output tell you?",
"""OS details: Microsoft Windows Server 2016 or Windows 10 1709 - 1909
Network Distance: 1 hop""",
  ["The target is likely a Windows 10/Server 2016 machine on the same local network", "It's definitely Linux",
   "The host is 1 km away", "OS detection failed"], 0,
  "1 hop = directly connected network. OS detection gives a best guess, not certainty.")
OUT(3, "This Nmap result is suspicious. What's the most likely explanation?",
"""Not shown: 0 closed ports
PORT      STATE SERVICE
1/tcp     open  tcpmux
3/tcp     open  compressnet
...(all 1000 ports open)""",
  ["A firewall/IPS or tarpit is answering every port to confuse scanners", "The host really runs 1000 services",
   "Nmap is broken", "The host is a printer"], 0,
  "Validate with version detection; if no real banners come back, it's a decoy device.")
OUT(2, "Which port is the most attractive for an attacker here and why?",
"""135/tcp  open msrpc
139/tcp  open netbios-ssn
445/tcp  open microsoft-ds  Windows 7 Professional 7601 SP1
3389/tcp open ms-wbt-server""",
  ["445: SMB on Windows 7 SP1 may be vulnerable to MS17-010 (EternalBlue)", "135: always safe", "139 only", "None"], 0,
  "An unpatched Windows 7 with SMB exposed is a top-priority target to verify.")

topic("Host discovery")
M(1, "A ping sweep is used to:", ["Find which hosts are alive in a range", "Crack passwords", "Find web directories", "Decrypt traffic"], 0,
  "Tools: nmap -sn, fping, netdiscover, Angry IP Scanner.")
M(2, "On a local Ethernet segment, Nmap host discovery uses ___ by default because it's very reliable.", ["ARP requests", "ICMP timestamp", "DNS queries", "HTTP GET"], 0,
  "Hosts must answer ARP to communicate, so firewalls rarely block it on the LAN.")
M(1, "netdiscover is a tool for:", ["ARP-based discovery of live hosts on a local network", "Web fuzzing", "Hash cracking", "APK analysis"], 0,
  "e.g. netdiscover -r 192.168.1.0/24")
M(2, "Why might a live host not respond to ping?", ["Its firewall blocks ICMP", "It has no IP", "It's always down", "Ping only works on Linux"], 0,
  "This is why -Pn exists.")
M(1, "hping3 is a tool for:", ["Crafting custom TCP/UDP/ICMP packets", "Cracking hashes", "OSINT", "Mobile testing"], 0,
  "Useful for firewall testing and custom scans.")
M(2, "Masscan is known for:", ["Scanning very large ranges extremely fast", "Exploiting SMB", "Decompiling APKs", "Phishing"], 0,
  "It can scan the whole internet quickly. Rate limits must respect the RoE and client network.")

topic("OS fingerprinting & banners")
X(2, "Match the fingerprinting type.",
  [("Active OS fingerprinting", "Sends crafted probes and analyses responses (Nmap -O)"),
   ("Passive OS fingerprinting", "Analyses sniffed traffic without sending packets (p0f)")],
  "Passive fingerprinting is stealthier but needs traffic to observe.")
MS(2, "Which packet characteristics help identify an OS? (Select all)",
  ["Initial TTL", "TCP window size", "TCP options order", "The colour of the server rack"], [0, 1, 2],
  "Different OS network stacks have different defaults.")
M(2, "p0f is a tool for:", ["Passive OS fingerprinting", "Active port scanning", "Wi-Fi cracking", "SQL injection"], 0,
  "It identifies systems from traffic it observes.")
M(1, "Why is knowing the target OS useful?", ["Exploits and privilege escalation techniques are OS-specific", "It changes the IP address", "It's required by law", "It speeds up the network"], 0,
  "A Windows exploit won't work on Linux and vice versa.")
M(2, "Banner grabbing with telnet: 'telnet 10.10.10.5 80' then typing 'HEAD / HTTP/1.0' and Enter twice returns:",
  ["HTTP response headers including the Server banner", "The website's database", "SSH keys", "Nothing ever"], 0,
  "Manual banner grabbing is quiet and doesn't need special tools.")

topic("Enumeration")
M(1, "Enumeration differs from scanning because it:",
  ["Actively extracts detailed info (users, shares, groups, services) via connections", "Only finds live hosts",
   "Is always passive", "Happens after reporting"], 0,
  "It usually involves authenticated or semi-authenticated queries to services.")
X(2, "Match the enumeration target to the service.",
  [("Shares, users, policies on Windows", "SMB / NetBIOS (139/445)"), ("Device info via community strings", "SNMP (161 UDP)"),
   ("Directory users and groups", "LDAP (389)"), ("Valid email users via VRFY/EXPN", "SMTP (25)"),
   ("Exported file systems", "NFS (2049)")],
  "Each service leaks different information.")
X(2, "Match the enumeration tool to its service.",
  [("enum4linux", "SMB/NetBIOS on Windows & Samba"), ("snmpwalk", "SNMP"), ("smbclient", "Listing/accessing SMB shares"),
   ("showmount", "NFS exports"), ("ldapsearch", "LDAP")],
  "Most are in Kali by default.")
T(2, "Type the smbclient command to list shares on 10.10.10.5 with no password (null session).", ["smbclient -L //10.10.10.5 -N", "smbclient -N -L //10.10.10.5", "smbclient -L \\\\10.10.10.5 -N", "smbclient -L 10.10.10.5 -N"],
  "-L lists shares; -N means no password.")
T(2, "Type the enum4linux command to run all simple enumeration against 10.10.10.5.", ["enum4linux -a 10.10.10.5"],
  "-a runs users, shares, groups, password policy, OS info and more.")
T(2, "Type the snmpwalk command to walk SNMPv2c on 10.10.10.5 with community 'public'.", ["snmpwalk -v2c -c public 10.10.10.5", "snmpwalk -c public -v2c 10.10.10.5", "snmpwalk -v 2c -c public 10.10.10.5"],
  "A successful walk can reveal processes, installed software, users and network interfaces.")
T(2, "Type the command to list NFS exports on 10.10.10.5.", ["showmount -e 10.10.10.5"],
  "An export like '/home *' means anyone can mount it.")
M(2, "A 'null session' in SMB is:", ["An unauthenticated connection to the IPC$ share", "A crashed session", "An encrypted session", "A session with admin rights"], 0,
  "Older Windows allowed null sessions to enumerate users and shares.")
M(2, "SMTP enumeration with VRFY lets an attacker:", ["Check whether usernames/mailboxes exist", "Read all email", "Send spam only", "Get the admin password"], 0,
  "smtp-user-enum automates this. Disable VRFY/EXPN to mitigate.")
M(2, "NetBIOS name enumeration on Windows can be done with:", ["nbtstat -A <ip>", "ipconfig /all", "ping -t", "tracert"], 0,
  "On Linux, nmblookup -A or nbtscan.")
M(2, "SNMP OID 1.3.6.1.2.1.25.4.2.1.2 typically returns:", ["Running process names", "Wi-Fi passwords", "DNS records", "Email addresses"], 0,
  "SNMP MIBs expose a lot. Restrict SNMP and use v3.")
M(2, "DNS enumeration during scanning includes:", ["Zone transfers, brute-forcing names and reverse lookups", "ARP spoofing", "Password cracking", "Keylogging"], 0,
  "dnsrecon, dnsenum and fierce automate this.")
T(2, "Type the dnsenum command to enumerate example.com.", ["dnsenum example.com"],
  "dnsenum tries zone transfers, brute force and Google scraping.")
M(2, "NTP enumeration (e.g. ntpq/ntpdc) can reveal:", ["Hosts that synchronise with the server and system info", "Passwords", "Web pages", "Source code"], 0,
  "Old 'monlist' was also abused for DDoS amplification.")
M(2, "Banner and service enumeration is valuable because:", ["Exact versions let you look up matching CVEs and exploits", "It's required to scan", "It encrypts traffic", "It patches the target"], 0,
  "searchsploit 'vsftpd 2.3.4' immediately shows known exploits.")
T(2, "Type the searchsploit command to search for exploits for 'apache 2.4.49'.", ["searchsploit apache 2.4.49", "searchsploit \"apache 2.4.49\""],
  "searchsploit searches a local copy of Exploit-DB. Apache 2.4.49 has a known path traversal/RCE (CVE-2021-41773).")
M(2, "Enumeration countermeasures include:", ["Disable null sessions, restrict SNMP, remove banners and unused services", "Open more ports", "Use default passwords", "Disable logging"], 0,
  "Reducing information leakage slows attackers down.")

topic("Evasion & ethics")
X(3, "Match the Nmap evasion option.",
  [("-f", "Fragment packets"), ("-D RND:10", "Use decoy source addresses"), ("--source-port 53", "Spoof source port to look like DNS"),
   ("--data-length 25", "Append random data to packets")],
  "Use evasion only if the RoE allows testing IDS/firewall bypass.")
M(2, "Why might a tester deliberately run a slow -T1 scan?", ["To test whether the IDS detects low-and-slow scanning", "To use less electricity", "Because -T4 is illegal", "To find more ports"], 0,
  "It measures detection capability, often in red team style engagements.")
M(1, "Scanning a network you are not authorised to test is:", ["Potentially illegal and unethical", "Always fine if passive", "Fine if you're a student", "Required for learning"], 0,
  "Use labs like Metasploitable 2 or scanme.nmap.org, which explicitly allows light scanning.")
M(2, "scanme.nmap.org exists so that:", ["People can legally test Nmap against it (lightly, not brute-force)", "Anyone can hack it", "It hosts Nmap's source code", "It's a honeypot for police"], 0,
  "It's provided by the Nmap project for learning.")
M(2, "Network diagrams drawn after scanning help:", ["Visualise hosts, segments and attack paths for the report", "Speed up exploits", "Crack passwords", "Replace scanning"], 0,
  "Tools like Zenmap topology view, or manual diagrams.")
