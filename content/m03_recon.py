from qb import *
mod("m03")

topic("Passive vs active")
M(1, "Passive reconnaissance means:",
  ["Gathering information without directly interacting with the target's systems",
   "Scanning all ports slowly", "Exploiting without permission", "Sending phishing emails"], 0,
  "Examples: WHOIS, search engines, certificate logs, social media. The target can't see you.")
MS(1, "Which of these are PASSIVE recon activities? (Select all)",
  ["Searching crt.sh certificate transparency logs", "Reading the company's LinkedIn employee list",
   "Running an Nmap SYN scan", "Checking archived pages on the Wayback Machine"], [0, 1, 3],
  "Nmap sends packets to the target, which makes it active.")
MS(2, "Which are ACTIVE reconnaissance? (Select all)",
  ["Banner grabbing with netcat", "DNS zone transfer attempt against the target's name server",
   "Directory brute-forcing the website", "Reading a news article about the company"], [0, 1, 2],
  "Anything that touches target infrastructure is active and may be logged.")
M(1, "OSINT stands for:", ["Open Source Intelligence", "Operating System Intrusion", "Online Security Integration", "Open Server Interface"], 0,
  "Information from publicly available sources.")
M(2, "Why is reconnaissance often called the most important phase?",
  ["Everything later depends on knowing the full attack surface", "It is the only legal phase",
   "It produces the final report", "It requires no skill"], 0,
  "A forgotten subdomain or exposed dev server is often the easiest way in.")

topic("WHOIS & DNS")
M(1, "A WHOIS lookup can reveal:",
  ["Domain registrar, registration/expiry dates, name servers and sometimes contact details",
   "The website's source code", "Users' passwords", "Open ports"], 0,
  "Many domains use privacy protection now, but name servers and dates are still useful.")
T(1, "Type the command to perform a WHOIS lookup on example.com.", ["whois example.com"],
  "whois queries registry databases for domain registration info.")
X(1, "Match the DNS record type to what it stores.",
  [("A", "IPv4 address"), ("AAAA", "IPv6 address"), ("MX", "Mail server"),
   ("NS", "Authoritative name servers"), ("CNAME", "Alias to another domain name"), ("TXT", "Free text, e.g. SPF or verification tokens")],
  "Each record type reveals a different piece of the infrastructure.")
M(2, "Which DNS record could reveal which third-party services a company uses (e.g. 'google-site-verification')?", ["TXT", "A", "PTR", "SOA"], 0,
  "TXT records often contain SPF, DMARC and SaaS verification strings.")
M(2, "A PTR record is used for:", ["Reverse DNS: IP address to hostname", "Mail routing", "IPv6 addresses", "Aliases"], 0,
  "Reverse lookups across an IP range can reveal hostnames.")
M(2, "A DNS zone transfer (AXFR) is a vulnerability when:",
  ["The name server allows it to anyone, leaking all records in the zone",
   "It is restricted to secondary name servers", "It uses TCP", "The domain uses HTTPS"], 0,
  "Zone transfers should only be allowed to authorised secondary servers.")
T(2, "Type the dig command to attempt a zone transfer of example.com from name server ns1.example.com.",
  ["dig axfr example.com @ns1.example.com", "dig @ns1.example.com example.com axfr", "dig axfr @ns1.example.com example.com", "dig @ns1.example.com axfr example.com"],
  "If successful you receive every record in the zone, including internal hostnames.", hint="dig axfr <domain> @<server>")
T(1, "Type the dig command to look up the MX records of example.com.", ["dig mx example.com", "dig example.com mx"],
  "MX records show the mail servers, which hint at the email provider (e.g. Google Workspace, Microsoft 365).")
T(1, "Type the nslookup command to find the IP address of example.com.", ["nslookup example.com"],
  "nslookup is available on both Windows and Linux.")
OUT(2, "Read this dig output. Which email provider does the company likely use?",
""";; ANSWER SECTION:
corp.example.  300  IN  MX  0 corp-example.mail.protection.outlook.com.""",
  ["Microsoft 365 / Exchange Online", "Google Workspace", "Zoho Mail", "Self-hosted Postfix"], 0,
  "mail.protection.outlook.com is Microsoft 365's mail gateway. This shapes phishing and password-spray testing (e.g. Azure AD/Entra ID).")
M(2, "SPF, DKIM and DMARC records protect against:", ["Email spoofing", "SQL injection", "Port scanning", "Brute-forcing SSH"], 0,
  "A missing or 'p=none' DMARC policy means attackers can more easily spoof the company's domain in phishing.")
OUT(2, "What does this DMARC record tell a tester?",
"""_dmarc.example.com. TXT "v=DMARC1; p=none; rua=mailto:dmarc@example.com" """,
  ["The domain only monitors spoofed mail and does not reject or quarantine it", "Spoofed mail is always rejected",
   "DKIM is disabled", "The domain has no mail server"], 0,
  "p=none = monitoring only. Spoofed emails may still be delivered, which is worth reporting for social engineering risk.")

topic("Subdomains & certificates")
M(1, "Why are subdomains valuable to find?",
  ["Forgotten dev, staging or admin subdomains are often less secure", "They are always out of scope",
   "They contain the company's passwords", "They speed up scanning"], 0,
  "dev.example.com or old.example.com often run outdated, unpatched software.")
M(2, "Certificate Transparency logs (e.g. crt.sh) help recon because:",
  ["Every publicly trusted TLS certificate is logged, revealing subdomain names", "They show private keys",
   "They list open ports", "They contain employee emails"], 0,
  "Searching %.example.com on crt.sh often reveals dozens of subdomains passively.")
X(2, "Match the subdomain-discovery tool to its approach.",
  [("Subfinder / Amass (passive)", "Queries many public data sources"),
   ("Gobuster dns / ffuf", "Brute-forces names from a wordlist"),
   ("crt.sh", "Searches certificate transparency logs")],
  "Combine passive sources with brute force for best coverage.")
T(2, "Type the gobuster command (dns mode) to brute-force subdomains of example.com with wordlist subs.txt.",
  ["gobuster dns -d example.com -w subs.txt", "gobuster dns -w subs.txt -d example.com", "gobuster dns --domain example.com -w subs.txt", "gobuster dns -d example.com --wordlist subs.txt"],
  "dns mode resolves each candidate name. (Newer gobuster versions also accept --domain.)", hint="gobuster dns -d ... -w ...")
M(3, "A subdomain's CNAME points to an unclaimed cloud resource (e.g. a deleted GitHub Pages or S3 bucket). This can lead to:",
  ["Subdomain takeover", "SQL injection", "ARP spoofing", "Kerberoasting"], 0,
  "An attacker claims the resource and serves content on the company's trusted subdomain.")
M(2, "A 'wildcard DNS' record (*.example.com) affects subdomain brute-forcing because:",
  ["Every guessed name resolves, creating false positives", "It blocks all DNS queries", "It hides MX records", "It encrypts DNS"], 0,
  "Good tools detect wildcard responses and filter them out.")

topic("Search engines & OSINT tools")
X(1, "Match the Google dork operator to what it does.",
  [("site:", "Restrict results to one domain"), ("filetype:", "Find a specific file extension"),
   ("intitle:", "Words in the page title"), ("inurl:", "Words in the URL")],
  "Google dorking finds exposed files and admin panels already indexed by Google.")
T(2, "Type a Google dork to find PDF files on example.com.", ["site:example.com filetype:pdf", "filetype:pdf site:example.com", "site:example.com ext:pdf", "ext:pdf site:example.com"],
  "Exposed documents can leak usernames (in metadata), internal paths and software versions.", hint="site: + filetype:")
M(2, "The Google Hacking Database (GHDB) on Exploit-DB contains:", ["Pre-built Google dorks that find sensitive exposures", "Exploit code for Google", "Google employees' data", "Leaked passwords"], 0,
  "Use dorks only to gather information; don't access data you aren't authorised to.")
M(1, "Shodan is a search engine for:", ["Internet-connected devices and their exposed services/banners", "Web page text", "Academic papers", "Social media posts"], 0,
  "Shodan shows open ports, banners, certificates and sometimes vulnerabilities, without you scanning the target.")
T(2, "Type the Shodan filter to search for hosts belonging to the organisation 'Example Corp'.", ['org:"example corp"', "org:\"Example Corp\""],
  "Other useful filters: hostname:, net:, port:, product:, country:.", hint='org:"..."')
M(1, "theHarvester is used to collect:", ["Emails, subdomains, hosts and names from public sources", "Password hashes", "Wi-Fi handshakes", "Source code"], 0,
  "Email lists help with phishing scope and username format discovery.")
M(2, "Why do testers try to determine a company's email/username format (e.g. first.last@)?",
  ["To build valid username lists for password spraying or phishing simulation", "To send spam", "To find open ports", "To decrypt TLS"], 0,
  "Knowing the format turns a list of employee names into likely valid accounts.")
M(1, "The Wayback Machine (archive.org) can reveal:", ["Old versions of pages, removed files and historical endpoints", "Current server passwords", "Live firewall rules", "Private Git repos"], 0,
  "Old JavaScript files and endpoints may still work even if no longer linked.")
M(2, "Metadata in documents (PDF/DOCX/images) can leak:", ["Author usernames, software versions and internal file paths", "Database passwords always", "TLS private keys", "Nothing useful"], 0,
  "Tools like exiftool extract it. Images can also contain GPS coordinates.")
T(1, "Type the command to view metadata of the file report.pdf using exiftool.", ["exiftool report.pdf"],
  "Look for Author, Creator, Producer and path fields.")
M(2, "Searching GitHub for a company's domain name can reveal:", ["Accidentally committed API keys, passwords and internal code", "Its stock price", "Its CVSS scores", "Its Wi-Fi password always"], 0,
  "Tools like truffleHog and gitleaks scan repos and history for secrets.")
M(2, "A secret was committed to Git and then deleted in a later commit. Is it still exposed?",
  ["Yes, it remains in the Git history unless history is rewritten and the secret rotated", "No, deleting it removes it",
   "Only if the repo is private", "Only for 24 hours"], 0,
  "The fix is always to rotate (change) the leaked secret.")
M(2, "Breach-data checking services (like Have I Been Pwned) help a tester:",
  ["Show the client which employee accounts appeared in past breaches", "Download plaintext passwords to log in",
   "Scan ports", "Bypass MFA"], 0,
  "Reporting exposure is fine; using leaked passwords against accounts must be explicitly authorised.")
M(1, "Maltego is mainly used for:", ["Visual link analysis of OSINT relationships", "Exploiting buffer overflows", "Wireless cracking", "Reverse engineering APKs"], 0,
  "It graphs connections between domains, people, emails and infrastructure.")
M(2, "recon-ng is:", ["A modular OSINT/recon framework", "A password cracker", "A packet sniffer", "A vulnerability scanner for Windows"], 0,
  "It works like Metasploit but for reconnaissance modules.")

topic("Web fingerprinting")
M(1, "Banner grabbing means:", ["Reading the service's greeting/version information", "Stealing the company logo", "Downloading the homepage", "Brute-forcing logins"], 0,
  "Banners like 'Apache/2.4.29 (Ubuntu)' let you search for known vulnerabilities.")
T(1, "Type a netcat command to grab the banner from port 22 on 10.10.10.5.", ["nc 10.10.10.5 22", "nc -nv 10.10.10.5 22", "nc -v 10.10.10.5 22", "netcat 10.10.10.5 22"],
  "The SSH service immediately sends its version string, e.g. SSH-2.0-OpenSSH_8.2p1.")
OUT(1, "What can you learn from this HTTP response header?",
"""HTTP/1.1 200 OK
Server: Apache/2.4.29 (Ubuntu)
X-Powered-By: PHP/7.2.24""",
  ["The web server and PHP versions, both outdated and worth checking for CVEs", "The admin password",
   "That the site is unbreakable", "The database name"], 0,
  "Version disclosure is a low-severity finding on its own but speeds up attacks. Recommend hiding version headers.")
M(1, "WhatWeb and Wappalyzer are used to:", ["Identify technologies used by a website (CMS, frameworks, servers)", "Crack hashes", "Capture packets", "Exploit SMB"], 0,
  "Knowing it's WordPress 5.x or Laravel guides the next tests.")
M(1, "robots.txt can be useful in recon because:", ["It sometimes lists hidden paths the owner doesn't want indexed", "It contains passwords", "It disables the firewall", "It lists open ports"], 0,
  "Disallow: /admin/ tells you exactly where to look. It is not a security control.")
M(2, "sitemap.xml helps a tester by:", ["Listing URLs the site wants indexed, revealing structure", "Showing server logs", "Listing user accounts", "Disabling caching"], 0,
  "Combined with crawling and brute-forcing it improves coverage.")
M(2, "wafw00f is used to:", ["Detect whether a Web Application Firewall protects a site", "Crack Wi-Fi", "Brute-force FTP", "Generate payloads"], 0,
  "Knowing a WAF exists explains blocked payloads and guides careful testing.")
M(2, "Looking at a website's JavaScript files during recon can reveal:", ["API endpoints, hidden parameters and sometimes hard-coded keys", "The server's root password", "Nothing; JS is compiled", "Only CSS styles"], 0,
  "Front-end code is fully visible to the client, so never put secrets in it.")
M(2, "Viewing HTML source comments might reveal:", ["Developer notes, old endpoints or test credentials", "Kernel version", "Router configuration", "Wi-Fi keys"], 0,
  "e.g. <!-- TODO remove test login test:test123 -->")

topic("People & organisation")
M(1, "LinkedIn is useful in OSINT for identifying:", ["Employee names, roles and technologies used", "Server passwords", "Open ports", "Exploit code"], 0,
  "Job postings often reveal the tech stack ('experience with Fortinet, Splunk, SAP').")
M(2, "A company job posting asks for 'experience administering Citrix NetScaler and Palo Alto firewalls'. This tells a tester:",
  ["Likely technologies in use, guiding later vulnerability research", "Nothing useful", "The admin password", "That testing is not allowed"], 0,
  "Job ads are a passive way to map the tech stack.")
M(2, "ASN (Autonomous System Number) lookups help reconnaissance by:", ["Revealing IP ranges owned by the organisation", "Showing website text", "Cracking hashes", "Listing employees"], 0,
  "Always confirm ranges are in scope; shared hosting/cloud IPs may belong to others.")
M(2, "Why must you verify that discovered IPs actually belong to the client before testing?",
  ["Testing a third party's IPs without permission is unauthorised", "It makes scans faster", "To improve CVSS", "It is not necessary"], 0,
  "Cloud IPs get reassigned, so a 'client IP' from an old record might now belong to someone else.")
O(2, "Order a sensible external recon workflow.",
  ["Confirm scope & owned domains/IP ranges", "Passive OSINT (WHOIS, DNS, CT logs)", "Enumerate subdomains",
   "Resolve and probe for live hosts/web services", "Fingerprint technologies", "Prioritise targets for scanning"],
  "Start quiet and broad, then narrow down to the most promising targets.")
M(2, "httpx (by ProjectDiscovery) is commonly used to:", ["Probe a list of hosts for live web servers, status codes and titles", "Crack passwords", "Exploit SQLi", "Sniff packets"], 0,
  "It quickly turns a list of subdomains into a list of live web targets.")
M(2, "Aquatone/EyeWitness-style tools are used to:", ["Screenshot many web services for quick visual triage", "Brute-force SSH", "Analyse malware", "Crack WPA2"], 0,
  "Screenshots help you spot login panels and default pages fast.")
M(3, "You find an exposed '.git' directory at https://target/.git/. What is the risk?",
  ["Attackers may download the repository, including source code and secrets", "None; .git is harmless",
   "It only reveals the Git version", "It enables DNS zone transfer"], 0,
  "Tools like git-dumper reconstruct the repo. Block access to /.git on web servers.")
M(2, "A '.env' file accessible on a web server is critical because it often contains:", ["Database credentials, API keys and app secrets", "CSS styles", "Public images", "The robots.txt"], 0,
  "Environment files must never be web-accessible.")

topic("Competitive intelligence")
M(1, "In footprinting, 'competitive intelligence' refers to:",
  ["Legally gathering business information about a target from public sources (products, partners, financials, staff)",
   "Hacking a competitor's database", "Running a vulnerability scanner", "Bribing employees"], 0,
  "CI uses public, legal sources: annual reports, press releases, job ads, patents, partner pages.")
MS(2, "Which are legitimate competitive-intelligence sources? (Select all)",
  ["Company annual reports and investor filings", "Press releases and news articles",
   "Job postings and LinkedIn", "An employee's private email inbox"], [0, 1, 2],
  "Accessing private mailboxes is illegal. CI must stay within public information.")
M(2, "Why does competitive intelligence matter to a penetration tester?",
  ["It reveals partners, acquisitions, technologies and people that widen the attack surface",
   "It provides exploit code", "It replaces scanning", "It is only used by marketing teams"], 0,
  "A recent acquisition, for example, may bring a poorly secured network into the company.")
M(2, "In India, a company's statutory filings (directors, registered address, financials) can be found on:",
  ["The MCA (Ministry of Corporate Affairs) portal", "CERT-In", "Shodan", "crt.sh"], 0,
  "MCA21 filings are public; the US equivalent is SEC EDGAR.")
M(1, "Footprinting is best described as:",
  ["Building a profile of the target's systems, people and security posture before attacking",
   "Deleting logs after an attack", "Writing the final report", "Cracking passwords"], 0,
  "It's the first phase of the CEH methodology: footprint, scan, enumerate, gain access, escalate, maintain access, cover tracks.")
O(2, "Order the CEH hacking methodology phases.",
  ["Footprinting & reconnaissance", "Scanning", "Enumeration", "Gaining access", "Escalating privileges",
   "Maintaining access", "Covering tracks"],
  "Ethical hackers document 'covering tracks' to show defenders what to detect, rather than actually hiding.")
M(2, "Which footprinting objective focuses on discovering domain names, IP blocks and network ranges?",
  ["Network information", "Organisational information", "System information", "Personal information"], 0,
  "CEH groups footprinting goals into network, system and organisational information.")
M(2, "Website mirroring tools like HTTrack help footprinting by:",
  ["Downloading a site locally for offline analysis of structure, comments and links", "Exploiting the server",
   "Cracking passwords", "Changing DNS"], 0,
  "Offline copies make it easier to search for emails, comments and hidden links.")
M(2, "Email header analysis during footprinting can reveal:",
  ["Mail server IPs, internal hostnames and the email software used", "The recipient's password", "Open ports", "TLS private keys"], 0,
  "Received: headers trace the path an email took through servers.")
