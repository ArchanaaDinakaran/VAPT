from qb import *
mod("m11")

topic("Installing & using Kali")
M(1, "Kali Linux is maintained by:", ["Offensive Security (OffSec)", "Microsoft", "Google", "Rapid7"], 0,
  "It succeeded BackTrack (your textbook's 'BackTrack 4') in 2013.")
M(1, "Kali Linux is based on:", ["Debian", "Arch", "Fedora", "Windows"], 0,
  "It uses apt for package management.")
MS(1, "Which are valid ways to run Kali? (Select all)",
  ["As a virtual machine (VirtualBox/VMware)", "Bare-metal hard disk install", "Live USB", "WSL on Windows"], [0, 1, 2, 3],
  "VMs are best for students: snapshots let you roll back mistakes.")
M(2, "Why are VM snapshots useful when learning with Kali?", ["You can instantly restore a working state after breaking something", "They speed up the CPU", "They give root access", "They hide traffic"], 0,
  "Take one right after setup and updates.")
M(2, "Since Kali 2020.1, the default user model is:", ["A non-root user (kali/kali) using sudo when needed", "Always root/toor", "No password", "Guest only"], 0,
  "Older Kali/BackTrack used root:toor by default.")
T(1, "Type the command to update the package list and upgrade Kali.", ["sudo apt update && sudo apt full-upgrade -y", "sudo apt update && sudo apt upgrade -y", "sudo apt update && sudo apt full-upgrade", "sudo apt update && sudo apt upgrade", "apt update && apt upgrade"],
  "Kali is a rolling release; update regularly.")
T(1, "Type the command to install the package 'gobuster' on Kali.", ["sudo apt install gobuster", "sudo apt install gobuster -y", "apt install gobuster", "sudo apt-get install gobuster"],
  "Many tools are in metapackages like kali-linux-default and kali-tools-web.")
M(2, "Kali metapackages like 'kali-linux-large' are used to:", ["Install a predefined bundle of tools in one go", "Remove tools", "Change the kernel", "Encrypt the disk"], 0,
  "kali-linux-default is the standard set; large and everything add more.")
M(1, "Default wordlists in Kali are stored under:", ["/usr/share/wordlists", "/etc/wordlists", "/home/kali/lists", "/var/www"], 0,
  "SecLists (apt install seclists) adds many more under /usr/share/seclists.")
T(1, "Type the command to show your IP addresses on Kali.", ["ip a", "ip addr", "ifconfig", "ip address"],
  "You'll need it to set LHOST.")
T(1, "Type the Linux command to print the current directory.", ["pwd"], "Print working directory.")
T(1, "Type the Linux command to list all files including hidden ones, in long format.", ["ls -la", "ls -al", "ls -l -a", "ls -a -l"],
  "Hidden files start with a dot (e.g. .bash_history, .ssh).")
T(2, "Type the Linux command to make script.sh executable.", ["chmod +x script.sh", "chmod 755 script.sh", "chmod u+x script.sh"],
  "Then run it with ./script.sh")
T(2, "Type the command to start a netcat listener on port 4444.", ["nc -lvnp 4444", "nc -nlvp 4444", "nc -lvp 4444", "nc -lnvp 4444", "nc -nvlp 4444"],
  "-l listen, -v verbose, -n no DNS, -p port. Used to catch reverse shells.")
T(2, "Type the Linux command to search recursively for the word 'password' in /var/www.", ["grep -r password /var/www", "grep -ri password /var/www", "grep -R password /var/www", "grep -Ri password /var/www", "grep -rn password /var/www"],
  "Great for finding hard-coded credentials.")
X(1, "Match the Linux command to its purpose.",
  [("whoami", "Current username"), ("id", "User and group IDs"), ("ps aux", "Running processes"),
   ("netstat -tulnp / ss -tulnp", "Listening ports and owning processes"), ("cat /etc/os-release", "OS distribution info")],
  "These are the first commands after landing on any Linux box.")
M(2, "Which Kali service must be started before using Metasploit's database?", ["postgresql", "apache2", "ssh", "mysql"], 0,
  "sudo systemctl start postgresql, then msfdb init.")
T(2, "Type the command to start the Apache web server on Kali (systemd).", ["sudo systemctl start apache2", "systemctl start apache2", "sudo service apache2 start", "service apache2 start"],
  "Handy for hosting payloads in a lab. Files go in /var/www/html.")
T(2, "Type the one-line Python command to serve the current directory over HTTP on port 8000.", ["python3 -m http.server 8000", "python3 -m http.server", "python -m http.server 8000"],
  "Commonly used to transfer files to targets in labs.")

topic("Kali tool categories")
X(1, "Match the Kali menu category to an example tool.",
  [("Information Gathering", "Nmap"), ("Vulnerability Analysis", "Nikto"), ("Web Application Analysis", "Burp Suite"),
   ("Password Attacks", "John the Ripper"), ("Wireless Attacks", "Aircrack-ng"), ("Exploitation Tools", "Metasploit")],
  "Knowing categories helps you pick the right tool for a scenario, an explicit course objective.")
X(2, "Match the tool to its job.",
  [("Gobuster / ffuf / dirb", "Brute-force web directories and files"), ("Wireshark", "Packet analysis"), ("sqlmap", "Automated SQL injection"),
   ("Hydra", "Online login brute force"), ("Hashcat", "GPU hash cracking"), ("Burp Suite", "Intercepting web proxy")],
  "Expect scenario questions: 'Which tool would you use to...?'")
X(2, "Match more tools.",
  [("Aircrack-ng", "Wi-Fi WEP/WPA cracking suite"), ("Responder", "LLMNR/NBT-NS poisoning to capture hashes"),
   ("BloodHound", "Mapping Active Directory attack paths"), ("CrackMapExec / NetExec", "Swiss-army tool for SMB/AD networks"),
   ("Ghidra", "Reverse engineering binaries"), ("Autopsy", "Digital forensics")],
  "Kali includes forensics and reverse engineering tools too.")
M(1, "You need to find hidden directories like /admin on a website. Which tool?", ["Gobuster", "Hashcat", "Aircrack-ng", "Responder"], 0,
  "e.g. gobuster dir -u http://target -w /usr/share/wordlists/dirb/common.txt")
T(2, "Type the gobuster command to brute-force directories on http://10.10.10.5 using common.txt.", ["gobuster dir -u http://10.10.10.5 -w common.txt", "gobuster dir -w common.txt -u http://10.10.10.5"],
  "Add -x php,txt to also look for files with those extensions.")
M(1, "You captured a WPA2 handshake and want to test it against a wordlist. Which tool?", ["Aircrack-ng", "Nikto", "Nmap", "sqlmap"], 0,
  "aircrack-ng -w rockyou.txt capture.cap")
M(1, "You need to intercept and modify HTTP requests from a browser. Which tool?", ["Burp Suite", "John the Ripper", "Netdiscover", "Maltego"], 0,
  "Burp's Proxy listens on 127.0.0.1:8080 by default.")
M(2, "You want to see which ports a Windows service listens on from inside a shell. Which command?", ["netstat -ano", "ipconfig /all", "tasklist /svc only", "arp -a"], 0,
  "-a all, -n numeric, -o owning PID.")
M(2, "Which tool would you use to quickly check a list of 200 subdomains for live web servers?", ["httpx", "John", "Ettercap", "apktool"], 0,
  "httpx returns status codes, titles and technologies.")
M(2, "Which tool searches Exploit-DB offline?", ["searchsploit", "msfvenom", "hashid", "wpscan"], 0,
  "searchsploit -m <id> copies an exploit to your current directory.")
M(2, "Burp Suite Community vs Professional: a key limitation of Community is:", ["No automated active scanner and a throttled Intruder", "No proxy", "No Repeater", "It only works on Windows"], 0,
  "Community is still enough for manual testing and labs.")
M(2, "What does 'tmux' help with during engagements?", ["Keeping multiple terminal sessions in one window and persisting them", "Cracking passwords", "Scanning", "Encryption"], 0,
  "Sessions survive SSH disconnects.")

topic("Case studies")
M(2, "WannaCry (May 2017) spread automatically using:", ["The EternalBlue SMBv1 exploit (MS17-010)", "Phishing only", "SQL injection", "Log4j"], 0,
  "Microsoft had released the patch two months earlier. Unpatched systems were hit worldwide.")
M(2, "The 2017 Equifax breach (~147 million people) was caused by:", ["An unpatched Apache Struts vulnerability (CVE-2017-5638)", "Weak Wi-Fi", "A USB drop", "DNS spoofing"], 0,
  "A patch had been available for about two months. A lesson in patch management.")
M(2, "Log4Shell (CVE-2021-44228) was so severe because:", ["A simple logged string like ${jndi:ldap://...} could trigger remote code execution in a hugely popular Java library", "It only affected one website", "It needed physical access", "It was a phishing campaign"], 0,
  "CVSS 10.0. Organisations struggled even to find where Log4j was used, which pushed SBOM adoption.")
M(2, "Heartbleed (CVE-2014-0160) in OpenSSL allowed attackers to:", ["Read chunks of server memory, possibly including private keys and passwords", "Execute code via SQL", "Crash DNS", "Brute-force SSH"], 0,
  "A missing bounds check in the TLS heartbeat extension.")
M(2, "Shellshock (2014) affected:", ["Bash, allowing command execution via crafted environment variables (e.g. through CGI)", "Windows SMB", "Android WebView", "MySQL"], 0,
  "Web servers passing headers to Bash CGI scripts were remotely exploitable.")
M(2, "The SolarWinds attack (2020) is an example of:", ["A software supply-chain attack via a trojanised update", "SQL injection", "ARP poisoning", "Wi-Fi cracking"], 0,
  "Attackers compromised the build system so signed updates carried a backdoor (SUNBURST).")
M(2, "The MOVEit Transfer attacks (2023) by the Cl0p group exploited:", ["A SQL injection zero-day (CVE-2023-34362) for mass data theft", "Weak Wi-Fi passwords", "Bluetooth flaws", "Social media"], 0,
  "A modern reminder that SQL injection is still devastating.")
M(2, "The XZ Utils backdoor (CVE-2024-3094) was notable because:", ["A long-term trusted open-source maintainer persona inserted a backdoor affecting SSH on some Linux distros", "It was a phishing email", "It targeted printers", "It was a DDoS"], 0,
  "Caught before wide release by an engineer who noticed SSH logins were 500 ms slower.")
M(2, "The 2024 CrowdStrike outage (July 2024) is a case study in:", ["How a faulty security software update can cause massive availability loss", "SQL injection", "Ransomware", "Phishing"], 0,
  "Not an attack, but a reminder that availability is part of the CIA triad.")
M(2, "Ransomware groups commonly gain initial access through:", ["Exposed RDP/VPNs, phishing and unpatched edge devices", "Only physical theft", "Only zero-days", "Only insiders"], 0,
  "Mitigations: MFA on remote access, patching edge devices, offline backups.")
M(2, "The AIIMS Delhi ransomware incident (Nov 2022) highlighted:", ["The impact of ransomware on critical healthcare services in India", "A SQL injection in a bank", "A Wi-Fi hack", "A phishing simulation"], 0,
  "Systems were down for days, forcing manual operations.")
M(2, "Mirai (2016) built a huge botnet by:", ["Logging into IoT devices using default Telnet credentials", "Exploiting Log4j", "SQL injection", "Bluetooth"], 0,
  "It launched record DDoS attacks. Default credentials are a top IoT finding.")
M(2, "Citrix Bleed (CVE-2023-4966) allowed attackers to:", ["Leak session tokens from NetScaler devices and hijack authenticated sessions, even bypassing MFA", "Crack Wi-Fi", "Inject SQL", "Spoof DNS"], 0,
  "Connects directly to Unit 2's session hijacking topic.")
M(2, "Stuxnet (discovered 2010) is significant because it:", ["Was a cyberweapon that physically damaged industrial centrifuges via PLC manipulation", "Was the first phishing email", "Stole credit cards", "Was a Wi-Fi worm"], 0,
  "It used multiple Windows zero-days and infected air-gapped networks via USB.")
MS(2, "Common lessons across major breach case studies: (Select all)",
  ["Patch known vulnerabilities quickly", "Maintain an accurate asset inventory", "Use MFA and least privilege", "Disable all logging to save space"], [0, 1, 2],
  "Logging and monitoring help detect and investigate breaches.")
M(2, "PortSwigger's 'Daily Swig' and MITRE ATLAS case studies (listed in your course plan) are useful for:", ["Learning from real recent vulnerabilities and AI-system attacks", "Downloading malware", "Buying exploits", "Finding passwords"], 0,
  "ATLAS documents attacks on machine learning systems, an emerging area.")
M(2, "When presenting a vulnerability case study, which structure is most useful?", ["What happened, root cause, attack chain, impact, how it could have been prevented", "Only the attacker's name", "Only the date", "Only the CVSS"], 0,
  "Root cause and prevention are what make case studies educational.")
