from qb import *
mod("m01")

topic("Core concepts")
M(1, "What is the main difference between a Vulnerability Assessment (VA) and a Penetration Test (PT)?",
  ["VA identifies and ranks weaknesses; PT actively exploits them to prove real impact",
   "VA is done only on web apps; PT only on networks",
   "VA is always manual; PT is always automated",
   "There is no difference; the terms are interchangeable"], 0,
  "A VA is broad and finds/prioritises weaknesses (often with scanners). A PT goes deeper: it safely exploits weaknesses to show what an attacker could actually achieve.")
M(1, "In security, a 'vulnerability' is best defined as:",
  ["A weakness that could be exploited by a threat", "Any attacker trying to break in",
   "The financial loss after a breach", "A piece of code that attacks a system"], 0,
  "Vulnerability = weakness. Threat = who/what could exploit it. Exploit = the technique/code. Risk = likelihood x impact.")
M(1, "An 'exploit' is:",
  ["Code or a technique that takes advantage of a vulnerability", "A list of open ports",
   "A security policy document", "A firewall rule"], 0,
  "An exploit is the method that turns a vulnerability into actual unauthorised behaviour.")
M(1, "Risk is most commonly expressed as:",
  ["Likelihood x Impact", "Threat + Exploit", "Number of open ports", "Assets / Controls"], 0,
  "Risk combines how likely something is to happen with how bad it would be.")
X(1, "Match each term of the CIA triad to its meaning.",
  [("Confidentiality", "Only authorised people can read data"),
   ("Integrity", "Data is not altered without authorisation"),
   ("Availability", "Systems and data are accessible when needed")],
  "The CIA triad is the base model for what security protects. A DDoS hits availability; tampering hits integrity; a data leak hits confidentiality.")
M(1, "A DDoS attack primarily affects which part of the CIA triad?",
  ["Availability", "Confidentiality", "Integrity", "Non-repudiation"], 0,
  "Denial of service makes a system unavailable to legitimate users.")
M(1, "An attacker silently changes the amount in a bank transfer. Which CIA property is violated?",
  ["Integrity", "Availability", "Confidentiality", "Authentication"], 0,
  "Unauthorised modification of data breaks integrity.")
M(2, "Non-repudiation means:",
  ["A user cannot deny having performed an action", "Data cannot be read by outsiders",
   "Systems never go down", "Passwords are never reused"], 0,
  "Non-repudiation is provided by things like digital signatures and tamper-proof logs.")
M(1, "What is a 'zero-day' vulnerability?",
  ["A flaw unknown to the vendor with no patch available yet", "A vulnerability fixed on the first day",
   "A bug that only appears at midnight", "A vulnerability with a CVSS score of 0"], 0,
  "The vendor has had 'zero days' to fix it, so defenders have no patch.")
M(1, "What does 'attack surface' mean?",
  ["All the points where an attacker could try to enter or extract data", "The physical size of a server room",
   "The number of employees in IT", "The list of patched systems"], 0,
  "Every exposed service, input field, API, user and device adds to the attack surface. Reducing it is a core defence.")
M(2, "Which is an example of 'defense in depth'?",
  ["Firewall + MFA + endpoint protection + logging, so one failure is not fatal",
   "Using one very expensive firewall", "Keeping all servers in one network",
   "Relying only on antivirus"], 0,
  "Defense in depth layers multiple independent controls.")
M(2, "The 'principle of least privilege' says:",
  ["Users and services get only the access they need to do their job", "Admins should have all privileges",
   "Everyone gets read access by default", "Privileges are granted on request without review"], 0,
  "Least privilege limits damage when an account is compromised. Pentesters frequently find over-privileged accounts.")
TF(1, "A penetration test proves that a system is 100% secure if no vulnerabilities are found.", False,
   "A pentest is time-boxed and scope-limited. 'Nothing found' means nothing found within that scope and time, not perfect security.")
TF(1, "Vulnerability scanners can produce false positives that must be manually verified.", True,
   "Scanners often flag issues based on version banners. A tester confirms whether the issue is really exploitable.")
X(2, "Match the error type to its meaning.",
  [("False positive", "Reported as vulnerable but actually not"),
   ("False negative", "Actually vulnerable but not reported"),
   ("True positive", "Reported as vulnerable and really is")],
  "False negatives are the most dangerous: a real issue silently missed.")
M(2, "Which type of finding is the MOST dangerous for an organisation?",
  ["False negative", "False positive", "True negative", "Informational"], 0,
  "A false negative means a real vulnerability exists but nobody knows about it.")

topic("Testing approaches")
X(1, "Match the testing approach to the tester's starting knowledge.",
  [("Black box", "No prior knowledge of the target"),
   ("White box", "Full knowledge: source code, architecture, credentials"),
   ("Grey box", "Partial knowledge, e.g. a normal user account")],
  "Black box simulates an outside attacker; white box is most thorough; grey box balances realism and coverage.")
M(1, "A tester is given a normal user login and the app's URL but no source code. This is:",
  ["Grey box testing", "Black box testing", "White box testing", "Red box testing"], 0,
  "Partial knowledge (like a low-privilege account) = grey box.")
M(2, "Which approach usually finds the MOST vulnerabilities in a fixed time window?",
  ["White box", "Black box", "Blind testing", "Double-blind testing"], 0,
  "With source code and architecture details, the tester spends no time on discovery and can review logic directly.")
M(2, "In a 'double-blind' test:",
  ["Neither the tester knows the target in detail nor the defenders know the test is happening",
   "Two testers work without seeing each other's results", "The test is done with the screen off",
   "Only the CEO knows about the test"], 0,
  "Double-blind also tests the blue team's detection and response.")
X(2, "Match the team to its role.",
  [("Red team", "Emulates real adversaries to test detection and response"),
   ("Blue team", "Defends, monitors and responds to attacks"),
   ("Purple team", "Red and blue collaborating to improve defences")],
  "Red team engagements are goal-based and stealthy; pentests are usually broader and noisier.")
M(2, "How does a red team engagement differ from a typical penetration test?",
  ["Red team is objective-driven and stealthy, testing detection; pentest aims to find as many vulns as possible in scope",
   "Red team only uses automated scanners", "Pentests never involve exploitation", "There is no difference"], 0,
  "A pentest maximises coverage; a red team simulates a specific adversary reaching a goal while avoiding detection.")
M(1, "An internal penetration test simulates:",
  ["An attacker who already has access to the internal network (e.g. malicious insider or compromised laptop)",
   "An attacker on the public internet", "A physical break-in only", "A phishing email campaign only"], 0,
  "External tests start from the internet; internal tests start from inside the corporate network.")
M(1, "Social engineering testing targets:",
  ["People, through phishing, pretexting, vishing and similar techniques", "Only web servers",
   "Only wireless routers", "Database indexes"], 0,
  "Humans are often the weakest link; social engineering assessments must be explicitly authorised.")
X(2, "Match the social engineering technique to its description.",
  [("Phishing", "Fraudulent emails to steal credentials or deliver malware"),
   ("Vishing", "Voice/phone-based deception"),
   ("Smishing", "SMS-based deception"),
   ("Tailgating", "Following an authorised person through a secure door")],
  "Each uses deception rather than technical flaws.")
M(2, "'Pretexting' is:",
  ["Creating a believable invented scenario to get someone to share information",
   "Testing before the official start date", "Encrypting text before sending", "Writing the report preface"], 0,
  "Example: pretending to be IT support needing a password reset.")

topic("Methodologies & standards")
O(1, "Put the phases of a penetration test in the correct order.",
  ["Pre-engagement (scope & rules)", "Reconnaissance", "Scanning & enumeration",
   "Exploitation", "Post-exploitation", "Reporting"],
  "This mirrors PTES: plan, gather info, find weaknesses, exploit, assess impact, then report.")
M(1, "PTES stands for:",
  ["Penetration Testing Execution Standard", "Public Test Evaluation System",
   "Protocol Testing and Encryption Suite", "Penetration Tool Export Service"], 0,
  "PTES defines 7 phases from pre-engagement to reporting.")
M(1, "Which OWASP guide is a detailed methodology for testing web applications?",
  ["OWASP Web Security Testing Guide (WSTG)", "OWASP Top 10", "OWASP ZAP", "OWASP Juice Shop"], 0,
  "The Top 10 is an awareness list of risk categories; the WSTG is the step-by-step testing methodology.")
X(2, "Match the methodology/standard to its focus.",
  [("NIST SP 800-115", "US government technical guide to security testing"),
   ("OSSTMM", "Open-source manual measuring operational security"),
   ("OWASP WSTG", "Web application testing methodology"),
   ("PTES", "End-to-end penetration test execution phases")],
  "Testers often reference one or more of these in the report's methodology section.")
M(2, "PCI DSS requires penetration testing for organisations that:",
  ["Store, process or transmit payment card data", "Have more than 10 employees",
   "Run Linux servers", "Use cloud email"], 0,
  "PCI DSS (Requirement 11) mandates regular internal and external pentests for the cardholder data environment.")
M(2, "ISO/IEC 27001 is:",
  ["An international standard for information security management systems (ISMS)",
   "A Linux distribution for hacking", "A CVE scoring system", "A wireless encryption protocol"], 0,
  "Pentests are commonly used as evidence for ISO 27001 controls on technical vulnerability management.")
M(2, "MITRE ATT&CK is:",
  ["A knowledge base of real-world adversary tactics and techniques", "A vulnerability scanner",
   "A password cracking tool", "A firewall vendor"], 0,
  "ATT&CK organises techniques (e.g. T1110 Brute Force) under tactics (e.g. Credential Access). Reports often map findings to it.")
M(3, "In MITRE ATT&CK, 'Tactics' represent ___ while 'Techniques' represent ___.",
  ["the adversary's goal (why); how the goal is achieved",
   "the tool used; the operating system", "the CVE ID; the CVSS score", "the victim; the attacker"], 0,
  "Example: Tactic = Credential Access (why). Technique = OS Credential Dumping (how).")
O(2, "Order the Lockheed Martin Cyber Kill Chain stages.",
  ["Reconnaissance", "Weaponization", "Delivery", "Exploitation", "Installation",
   "Command & Control", "Actions on Objectives"],
  "Defenders try to break the chain as early as possible.")
M(1, "CVE stands for:",
  ["Common Vulnerabilities and Exposures", "Critical Vulnerability Evaluation",
   "Cyber Vulnerability Engine", "Common Virus Encyclopedia"], 0,
  "A CVE ID (e.g. CVE-2021-44228) uniquely names a publicly known vulnerability.")
M(1, "CWE (e.g. CWE-79) identifies:",
  ["A category/type of weakness, such as cross-site scripting", "A specific vulnerable product version",
   "A severity score", "An exploit author"], 0,
  "CVE = a specific instance in a product. CWE = the general weakness type behind it.")
M(1, "CVSS is used to:",
  ["Score the severity of a vulnerability from 0.0 to 10.0", "Name vulnerabilities",
   "Scan networks", "Encrypt reports"], 0,
  "Common Vulnerability Scoring System. v3.1: 0.1-3.9 Low, 4.0-6.9 Medium, 7.0-8.9 High, 9.0-10.0 Critical.")
T(1, "CVE-2021-44228 is the famous 2021 vulnerability in Apache Log4j. What is its popular name? (one word)",
  ["log4shell"], "Log4Shell allowed remote code execution via JNDI lookups in logged strings. It is a classic example of a critical CVSS 10.0 vulnerability.",
  hint="Log4____")

topic("Scope & rules of engagement")
M(1, "What MUST you have before starting any penetration test?",
  ["Written authorisation from the system owner defining scope", "A verbal OK from any employee",
   "A powerful laptop", "A Kali Linux certificate"], 0,
  "Without written permission from someone with authority, testing is unauthorised access, which is a crime.")
M(1, "The 'Rules of Engagement' (RoE) document defines:",
  ["How testing is done: timings, allowed techniques, contacts, and what is off-limits",
   "The final list of vulnerabilities", "The tester's salary", "The company's firewall rules"], 0,
  "RoE covers testing windows, allowed attacks (e.g. no DoS), emergency contacts and data handling.")
MS(2, "Which items normally belong in a pentest scope document? (Select all)",
  ["In-scope IP ranges, domains and applications", "Explicitly out-of-scope systems",
   "Testing dates and time windows", "The tester's personal social media passwords"], [0, 1, 2],
  "Scope defines exactly what may be tested and when. Anything not listed is out of scope.")
M(2, "During a test you discover a server that is not listed in scope but looks vulnerable. You should:",
  ["Not test it; note it and inform the client contact", "Exploit it to prove impact",
   "Scan it quietly", "Ask a colleague to test it instead"], 0,
  "Out-of-scope means no authorisation. Report its existence so the client can decide.")
M(2, "You find evidence that the client was already breached by a real attacker. The best action is:",
  ["Stop and immediately inform the client's designated contact per the RoE", "Continue testing and mention it in the final report",
   "Delete the attacker's files", "Post about it online"], 0,
  "An active compromise is an emergency; RoE should define the escalation contact.")
M(2, "A client's systems are hosted on AWS. Before testing, you should also check:",
  ["The cloud provider's penetration testing policy", "Nothing else; the client owns the servers",
   "The provider's stock price", "Whether AWS has a red team"], 0,
  "Cloud providers have policies on what testing is permitted (e.g. DoS is typically prohibited).")
M(1, "An NDA in a pentest engagement exists to:",
  ["Legally protect the confidentiality of client information the tester sees",
   "Allow the tester to publish findings", "Define the CVSS score", "Replace the authorisation letter"], 0,
  "Testers see sensitive data; the NDA binds them to keep it confidential.")
M(2, "Why is a 'get out of jail' letter (authorisation letter) useful during physical or on-site tests?",
  ["It proves to security staff or police that the activity is authorised",
   "It allows testing any building in the city", "It waives all legal responsibility", "It is required to buy tools"], 0,
  "It names the authoriser and an emergency contact who can confirm the engagement.")
TF(2, "Denial-of-service testing is allowed by default in every penetration test.", False,
   "DoS can cause outages; it must be explicitly permitted in the RoE, usually in a controlled window.")
M(2, "What is 'scope creep' in a pentest?",
  ["Testing gradually expanding beyond what was agreed", "A tool that crawls websites",
   "A slow network scan", "A type of malware"], 0,
  "Scope creep risks unauthorised testing and should be handled by formally updating scope.")

topic("Law & ethics (India focus)")
M(1, "In India, the main law dealing with cybercrime and unauthorised computer access is:",
  ["The Information Technology Act, 2000", "The Indian Contract Act, 1872",
   "The Copyright Act, 1957", "The Companies Act, 2013"], 0,
  "The IT Act 2000 (amended 2008) covers unauthorised access, data damage and related offences.")
M(2, "Under the IT Act 2000, Section 43 mainly deals with:",
  ["Civil liability (compensation) for unauthorised access or damage to a computer system",
   "Copyright of software", "Income tax on IT companies", "Telecom licensing"], 0,
  "Section 43 lists acts like unauthorised access, downloading data or introducing viruses, with liability to pay damages.")
M(2, "Section 66 of the IT Act 2000 makes the acts in Section 43 a criminal offence when they are done:",
  ["Dishonestly or fraudulently", "Accidentally", "With written permission", "On weekends"], 0,
  "Section 66 adds imprisonment and/or fine where the intent is dishonest or fraudulent. Authorisation is what separates a pentest from a crime.")
M(2, "Which section of the IT Act deals with identity theft (e.g. fraudulent use of someone's password)?",
  ["Section 66C", "Section 66A", "Section 80", "Section 10"], 0,
  "66C covers identity theft; 66D covers cheating by personation using a computer resource.")
M(2, "CERT-In is:",
  ["India's national nodal agency for responding to cybersecurity incidents",
   "A cybersecurity certification exam", "A private hacking group", "A browser extension"], 0,
  "CERT-In operates under MeitY. Its 2022 directions require certain cyber incidents to be reported within 6 hours.")
M(2, "Under CERT-In's April 2022 directions, specified cyber incidents must be reported within:",
  ["6 hours of noticing them", "30 days", "1 year", "No deadline"], 0,
  "This tight timeline is why pentesters who find active compromise must escalate immediately.")
M(2, "India's Digital Personal Data Protection (DPDP) Act, 2023 is relevant to pentesters because:",
  ["Testers may access personal data and must handle it lawfully and minimally",
   "It bans all penetration testing", "It sets CVSS scores", "It only applies to banks"], 0,
  "Testers should avoid exfiltrating real personal data and only prove access with minimal evidence.")
M(1, "What separates an ethical hacker from a criminal hacker?",
  ["Authorisation and intent", "The tools they use", "Their operating system", "Their skill level"], 0,
  "Ethical hackers use the same tools but only with permission and to improve security.")
M(2, "'Responsible disclosure' (coordinated disclosure) means:",
  ["Privately reporting a flaw to the vendor and allowing time to fix before going public",
   "Immediately posting the exploit online", "Selling the flaw to the highest bidder", "Never telling anyone"], 0,
  "Many organisations run a Vulnerability Disclosure Program (VDP) or bug bounty to receive reports.")
M(2, "A bug bounty program's rules say 'no automated scanning'. What should a researcher do?",
  ["Follow the rule; only test manually within the program's scope", "Scan anyway at night",
   "Scan a different company", "Ignore it if the payout is high"], 0,
  "Bug bounty policies are your authorisation. Breaking them removes legal safe harbour.")
TF(1, "Scanning a random company's website 'just to learn' without permission is legal as long as you don't exploit anything.", False,
   "Unauthorised scanning can still violate laws and terms of service. Practise on your own labs or legal platforms (TryHackMe, HackTheBox, DVWA).")
M(1, "Which is the SAFEST legal place for a student to practise exploitation?",
  ["Their own lab with intentionally vulnerable apps (DVWA, Metasploitable, Juice Shop)",
   "Their college's production website", "A neighbour's Wi-Fi", "A government portal"], 0,
  "Intentionally vulnerable labs exist exactly for safe, legal practice.")

topic("Security basics: crypto & auth")
X(1, "Match the concept to its description.",
  [("Encryption", "Reversible transformation using a key to protect confidentiality"),
   ("Hashing", "One-way fixed-length fingerprint of data"),
   ("Encoding", "Reversible format change with no secret key (e.g. Base64)")],
  "A classic mistake is treating Base64 as encryption. Anyone can decode it.")
M(1, "Base64 encoding provides:",
  ["No security at all; it is just a data format", "Strong encryption", "One-way hashing", "Digital signatures"], 0,
  "Finding credentials 'protected' only by Base64 is a common pentest finding.")
T(1, "Decode this Base64 string: YWRtaW4=", ["admin"],
  "YWRtaW4= decodes to 'admin'. Testers often see Base64 in cookies, HTTP Basic auth headers and tokens.", hint="5 lowercase letters")
M(2, "Symmetric encryption uses:",
  ["The same key to encrypt and decrypt", "A public key to encrypt and a private key to decrypt",
   "No key at all", "A hash instead of a key"], 0,
  "AES is symmetric. RSA/ECC are asymmetric (public/private key pairs).")
X(2, "Classify each algorithm.",
  [("AES", "Symmetric encryption"), ("RSA", "Asymmetric encryption"),
   ("SHA-256", "Hash function"), ("HMAC", "Keyed message authentication")],
  "Knowing the category tells you what security property each one provides.")
M(2, "Why should passwords be stored with a slow, salted hash like bcrypt or Argon2 instead of plain SHA-256?",
  ["Slow hashing and unique salts make brute-force and rainbow-table attacks far harder",
   "SHA-256 is reversible", "bcrypt makes passwords shorter", "SHA-256 is not a hash"], 0,
  "Fast hashes can be guessed billions of times per second on GPUs. Salts defeat precomputed tables.")
M(2, "A 'salt' in password hashing is:",
  ["A random value added to each password before hashing", "A secret key shared by all users",
   "The encrypted password", "A password complexity rule"], 0,
  "Unique salts mean identical passwords produce different hashes.")
M(1, "MD5 and SHA-1 are considered weak today mainly because:",
  ["Practical collision attacks exist against them", "They are too slow", "They are encryption, not hashing", "They require internet access"], 0,
  "Collisions mean two different inputs can be made to produce the same hash.")
X(1, "Match the authentication factor to its example.",
  [("Something you know", "Password or PIN"), ("Something you have", "OTP app or hardware key"),
   ("Something you are", "Fingerprint or face")],
  "MFA combines factors from different categories. Two passwords is NOT MFA.")
TF(1, "Using a password plus a security question is true multi-factor authentication.", False,
   "Both are 'something you know' — same factor type.")
M(2, "Authentication vs authorisation:",
  ["Authentication verifies who you are; authorisation decides what you may do",
   "They mean the same thing", "Authorisation happens before authentication", "Authentication is only for admins"], 0,
  "Many serious web bugs (like IDOR) are authorisation failures after correct authentication.")
M(2, "TLS mainly protects data:",
  ["In transit between client and server", "At rest on a hard disk", "In RAM only", "Inside the CPU cache"], 0,
  "TLS (the 'S' in HTTPS) encrypts and authenticates network traffic.")
M(3, "Which TLS/SSL versions should a tester flag as deprecated/insecure in 2026?",
  ["SSLv2, SSLv3, TLS 1.0 and TLS 1.1", "Only TLS 1.3", "TLS 1.2 and 1.3", "None; all are fine"], 0,
  "TLS 1.0/1.1 were formally deprecated (RFC 8996). Only TLS 1.2 and 1.3 should be enabled.")
M(2, "A 'Certificate Authority' (CA):",
  ["Issues and signs digital certificates that browsers trust", "Scans for vulnerabilities",
   "Assigns CVE IDs", "Hosts websites"], 0,
  "A self-signed or expired certificate is a common (usually low-to-medium) finding.")

topic("Careers & mindset")
X(1, "Match the certification to its style.",
  [("CEH", "Broad theory-heavy ethical hacking knowledge exam"),
   ("OSCP", "24-hour hands-on exploitation exam"),
   ("eJPT", "Entry-level practical junior pentester exam"),
   ("CompTIA PenTest+", "Vendor-neutral pentest knowledge with performance questions")],
  "Hands-on certs (OSCP, eJPT) are highly valued because they prove practical skill.")
M(1, "Which platform is designed for legally practising hacking in guided rooms and labs?",
  ["TryHackMe", "Instagram", "Google Docs", "Zoom"], 0,
  "TryHackMe, HackTheBox, PortSwigger Web Security Academy and PicoCTF are legal practice platforms.")
M(1, "Kali Linux is:",
  ["A Debian-based Linux distribution pre-loaded with penetration testing tools", "A Windows antivirus",
   "A cloud provider", "A programming language"], 0,
  "Parrot OS is a common alternative. The tools matter more than the distro.")
M(2, "Why should a tester take notes and screenshots throughout an engagement?",
  ["Evidence is needed to write an accurate, reproducible report", "To post on social media",
   "Notes are optional", "Only to bill more hours"], 0,
  "Good evidence lets the client reproduce and verify each finding.")
M(2, "What is a CTF (Capture The Flag) in cybersecurity?",
  ["A competition where you solve security challenges to find hidden 'flags'", "A firewall configuration",
   "A type of ransomware", "A government standard"], 0,
  "Jeopardy-style CTFs have categories like web, crypto, forensics, pwn and reversing.")
