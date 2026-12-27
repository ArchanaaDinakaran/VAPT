from qb import *
mod("m06")

topic("Vulnerability scanners")
M(1, "A vulnerability scanner works mainly by:",
  ["Comparing detected services, versions and configurations against a database of known vulnerabilities", "Manually exploiting every bug",
   "Reading the source code", "Guessing randomly"], 0,
  "It relies on plugins/signatures, so it only finds what it knows about.")
X(1, "Match the scanner to its type.",
  [("Nessus", "Commercial network vulnerability scanner (Tenable)"), ("OpenVAS / Greenbone", "Open-source network vulnerability scanner"),
   ("Nikto", "Web server scanner"), ("Burp Suite Scanner", "Web application scanner"), ("Qualys", "Cloud-based vulnerability management")],
  "Choose tools based on the target: network vs web app.")
M(1, "Nikto is used to:", ["Scan web servers for dangerous files, outdated versions and misconfigurations", "Crack Wi-Fi", "Decompile APKs", "Sniff traffic"], 0,
  "It's very noisy and easily detected.")
T(1, "Type the Nikto command to scan http://10.10.10.5.", ["nikto -h http://10.10.10.5", "nikto -h 10.10.10.5", "nikto -host http://10.10.10.5", "nikto -host 10.10.10.5"],
  "-h specifies the host.")
M(2, "Nessus plugins are written in:", ["NASL (Nessus Attack Scripting Language)", "Python", "Lua", "Java"], 0,
  "OpenVAS forked from Nessus and also uses NASL.")
M(2, "Authenticated (credentialed) scans are better because they:",
  ["Log in to check installed patches and configs, finding far more with fewer false positives", "Are faster to set up",
   "Don't need permission", "Exploit everything"], 0,
  "Unauthenticated scans see only what's exposed on the network.")
X(2, "Compare scan types.",
  [("Unauthenticated scan", "Attacker's outside view of exposed services"), ("Authenticated scan", "Deep view of patches and local configuration"),
   ("Agent-based scan", "Software installed on each host reports continuously")],
  "Mature programs combine them.")
M(2, "Why must scanner results be manually validated?", ["Scanners produce false positives based on banners or incomplete checks", "Scanners are always wrong", "It's legally required", "Reports need to be longer"], 0,
  "Validation separates real risk from noise before reporting.")
M(2, "A scanner reports 'Apache 2.4.29 vulnerable to CVE-X' but the Linux distribution backported the security patch. This is a:",
  ["False positive", "False negative", "True positive", "Zero-day"], 0,
  "Distros like Ubuntu/RHEL patch without changing the upstream version number, so banner-based checks mislead.")
M(2, "Why can vulnerability scans be risky on production systems?", ["Some checks can crash fragile services or devices", "They delete data always", "They change passwords", "They're illegal"], 0,
  "Old printers, ICS/SCADA and legacy apps can fall over. Coordinate timing and disable dangerous checks.")
M(2, "Why do testers schedule intensive scans outside business hours?", ["To minimise impact if something degrades", "Scanners only work at night", "To avoid detection", "To save electricity"], 0,
  "The RoE should specify scanning windows.")

topic("CVE, NVD & scoring")
M(1, "The NVD (National Vulnerability Database) adds what to CVE entries?", ["CVSS scores, CWE mapping and references", "Exploit code", "Source code", "Phishing templates"], 0,
  "NVD is run by NIST.")
X(1, "Match the CVSS v3.1 score range to its rating.",
  [("0.1 - 3.9", "Low"), ("4.0 - 6.9", "Medium"), ("7.0 - 8.9", "High"), ("9.0 - 10.0", "Critical")],
  "0.0 = None.")
X(2, "Match the CVSS base metric to what it measures.",
  [("Attack Vector (AV)", "Where the attacker must be: Network, Adjacent, Local, Physical"),
   ("Attack Complexity (AC)", "Conditions beyond the attacker's control"),
   ("Privileges Required (PR)", "Level of access needed before attacking"),
   ("User Interaction (UI)", "Whether a victim must do something"),
   ("Scope (S)", "Whether impact crosses into other components")],
  "Then C/I/A impact metrics complete the base score.")
M(2, "A remote, unauthenticated RCE with no user interaction and high C/I/A impact usually scores:", ["9.8 (Critical)", "4.3 (Medium)", "2.0 (Low)", "6.5 (Medium)"], 0,
  "Vector CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H = 9.8.")
OUT(2, "Interpret this CVSS vector.",
"""CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N""",
  ["Network attack, low complexity, no privileges, needs user interaction, scope changed, low C/I impact (typical reflected XSS)",
   "Physical attack needing admin rights", "Local privilege escalation", "Denial of service"], 0,
  "This is the classic reflected XSS vector, scoring 6.1 (Medium).")
M(2, "Which change usually LOWERS a CVSS base score?", ["Privileges Required changes from None to High", "Attack Vector changes from Local to Network", "Integrity impact from Low to High", "User Interaction from Required to None"], 0,
  "Needing high privileges first makes exploitation harder.")
M(3, "CVSS v4.0 (released 2023) introduced:", ["Attack Requirements (AT) metric and nomenclature like CVSS-BTE", "Removal of all base metrics", "A 0-100 scale", "Only a single metric"], 0,
  "v3.1 is still the most widely used in reports, but v4.0 adoption is growing.")
M(2, "EPSS (Exploit Prediction Scoring System) estimates:", ["The probability a vulnerability will be exploited in the wild soon", "The severity score", "The patch release date", "Number of affected users"], 0,
  "Combining CVSS (how bad) with EPSS (how likely) helps prioritise.")
M(2, "CISA's KEV (Known Exploited Vulnerabilities) catalog lists:", ["Vulnerabilities confirmed to be actively exploited", "All CVEs ever", "Only Windows bugs", "Bug bounty programs"], 0,
  "KEV items should be patched first.")
M(2, "Why isn't CVSS alone enough to prioritise fixes?", ["It ignores business context and whether exploits exist", "It's always wrong", "It only covers Linux", "It has no numbers"], 0,
  "A 9.8 on an isolated test box may matter less than a 7.5 on an internet-facing payment server.")

topic("Vulnerability management")
O(1, "Order the vulnerability management life cycle.",
  ["Discover / asset inventory", "Assess / scan", "Prioritise by risk", "Remediate", "Verify / rescan", "Report & monitor"],
  "It's a continuous cycle, not a one-time scan.")
M(1, "Remediation means:", ["Fixing the vulnerability (patching, configuration change, code fix)", "Ignoring it", "Writing a report", "Exploiting it"], 0,
  "If a fix isn't possible yet, mitigation (e.g. WAF rule) reduces risk.")
X(2, "Match the risk response.",
  [("Mitigate", "Apply controls to reduce risk"), ("Accept", "Formally decide to live with the risk"),
   ("Transfer", "Shift risk, e.g. cyber insurance"), ("Avoid", "Stop the risky activity entirely")],
  "Risk acceptance should be documented and signed off by management.")
M(2, "A 'compensating control' is:", ["An alternative control that reduces risk when the primary fix isn't possible", "A bonus for testers", "A type of exploit", "A scanner plugin"], 0,
  "Example: network isolation for a legacy server that can't be patched.")
M(2, "Retesting after remediation confirms:", ["The fix works and didn't introduce new issues", "The scanner is licensed", "Ports are open", "The report is long enough"], 0,
  "Clients often request a retest report.")
M(1, "Patch management is:", ["The process of testing and deploying software updates", "Repairing cables", "Writing exploits", "Phishing"], 0,
  "Most breaches exploit known, already-patched vulnerabilities.")
M(2, "The 'Vulnerability Mitigation Strategies' part of a VAPT report should include:",
  ["Specific, actionable fixes for each finding, ordered by risk", "Only the CVSS numbers", "The tester's biography", "Exploit code for attackers"], 0,
  "Good remediation advice is concrete: 'Upgrade OpenSSH to 9.x', not 'improve security'.")

topic("Reporting basics")
O(2, "Order a standard VAPT report.",
  ["Executive summary", "Scope & methodology", "Findings summary (risk table)", "Detailed findings with evidence",
   "Remediation recommendations", "Appendices (tool output, raw data)"],
  "Executives read the first page; engineers read the detailed findings.")
MS(2, "What should each detailed finding include? (Select all)",
  ["Title and severity", "Affected assets", "Steps to reproduce with evidence", "Remediation advice"], [0, 1, 2, 3],
  "Also useful: references (CVE/CWE) and business impact.")
M(2, "The executive summary should be written for:", ["Non-technical management", "Only developers", "Attackers", "Auditors' tools"], 0,
  "Focus on business risk, overall posture and key recommendations, without jargon.")
M(2, "Why should a report avoid including real sensitive data (e.g. full card numbers) found during testing?",
  ["Reports are shared widely and must not become a data leak themselves", "It makes the report too long", "It's not interesting", "Scanners hide it anyway"], 0,
  "Mask sensitive data: show just enough to prove access.")
M(2, "Severity vs risk in a report:", ["Severity is technical seriousness; risk adds likelihood and business impact", "They're identical", "Risk is always lower", "Severity includes cost"], 0,
  "Many reports present both CVSS severity and contextual risk.")

topic("Web vulnerability scanning")
M(2, "OWASP ZAP is:", ["A free, open-source web application security scanner/proxy", "A password cracker", "An Android emulator", "A network sniffer"], 0,
  "ZAP offers passive and active scanning plus a spider.")
M(2, "A passive web scan differs from an active scan because it:", ["Only observes traffic without sending attack payloads", "Exploits everything", "Runs faster always", "Needs root"], 0,
  "Active scans send payloads and can modify data, so be careful on production.")
M(2, "WPScan is specialised for:", ["WordPress sites: version, plugins, themes, users", "Windows patching", "Android apps", "Routers"], 0,
  "Outdated WordPress plugins are a huge source of vulnerabilities.")
T(2, "Type the WPScan command to enumerate users on http://target.com.", ["wpscan --url http://target.com --enumerate u", "wpscan --url http://target.com -e u", "wpscan --url target.com -e u", "wpscan --url target.com --enumerate u"],
  "Enumerated usernames can later be tested for weak passwords if allowed.")
M(2, "Why can automated web scanners miss business logic flaws?", ["They don't understand the application's intended rules (e.g. buying for ₹0)", "They don't send HTTP", "They only scan ports", "They're too slow"], 0,
  "Manual testing is essential for logic, authorisation and multi-step flaws.")
M(2, "Lynis is a tool for:", ["Auditing the security configuration of Linux/Unix hosts", "Cracking WPA", "Web fuzzing", "OSINT"], 0,
  "It's a host-based hardening scanner.")
