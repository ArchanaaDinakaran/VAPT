from qb import *
mod("m09")

topic("Fundamentals")
M(1, "SQL injection happens when:", ["User input is inserted into a SQL query without proper handling, changing the query's logic", "A database is slow", "A server uses HTTPS", "Passwords are hashed"], 0,
  "The root cause is mixing code (SQL) and data (user input).")
M(1, "SQL injection is categorised under which OWASP Top 10 (2021) category?", ["A03: Injection", "A01: Broken Access Control", "A07: Identification & Authentication Failures", "A10: SSRF"], 0,
  "Injection was #1 for years and dropped to #3 in 2021, still very common.")
M(1, "Which CWE ID represents SQL injection?", ["CWE-89", "CWE-79", "CWE-22", "CWE-352"], 0,
  "CWE-79 = XSS, CWE-22 = path traversal, CWE-352 = CSRF.")
MS(1, "What can a successful SQL injection lead to? (Select all)",
  ["Reading sensitive data", "Bypassing login", "Modifying or deleting data", "Sometimes executing OS commands"], [0, 1, 2, 3],
  "Impact depends on the DB, privileges and features (e.g. xp_cmdshell in MSSQL).")
M(1, "Which single character is most commonly used first to test for SQL injection?", ["' (single quote)", "# only", "@", "&"], 0,
  "A quote often breaks the query syntax and produces an error or behaviour change.")
OUT(1, "You enter a single quote in a search box and see this. What does it suggest?",
"""You have an error in your SQL syntax; check the manual that corresponds to your
MySQL server version for the right syntax to use near ''' at line 1""",
  ["Input reaches the SQL query unsanitised: likely SQL injection, and the DB is MySQL", "The site is secure", "A network error", "An XSS vulnerability"], 0,
  "Verbose DB errors also leak information. Errors should be logged, not shown to users.")

topic("Login bypass & logic")
S(1, "Click the line that makes this login vulnerable to SQL injection.",
  ["$user = $_POST['username'];", "$pass = $_POST['password'];",
   "$sql = \"SELECT * FROM users WHERE username='$user' AND password='$pass'\";",
   "$result = mysqli_query($conn, $sql);", "if (mysqli_num_rows($result) > 0) { login(); }"], [2],
  "User input is concatenated directly into the SQL string. Use prepared statements instead.")
M(1, "Entering  admin' --  as username in a vulnerable login works because:",
  ["-- comments out the rest of the query, removing the password check", "It's the admin's real password", "It encrypts the query", "It causes a timeout"], 0,
  "Query becomes: SELECT * FROM users WHERE username='admin' -- ' AND password='...'")
M(1, "The payload  ' OR '1'='1  works in a WHERE clause because:", ["'1'='1' is always true, so the condition matches every row", "It deletes the table", "It's a valid password", "It changes the DB"], 0,
  "Many logins then log in as the first user, often the admin.")
M(2, "In MySQL, which are valid comment syntaxes for SQL injection? ", ["-- (with a trailing space), # and /* */", "Only //", "Only ;;", "Only <!-- -->"], 0,
  "MySQL requires a space or control char after -- ; payloads often use '-- -'.")
M(2, "In Microsoft SQL Server and Oracle, the inline comment used to end an injected query is:", ["--", "#", "//", "%%"], 0,
  "# is MySQL-specific.")

topic("SQLi types")
X(1, "Match the SQL injection type.",
  [("In-band: Error-based", "Data extracted through database error messages"),
   ("In-band: UNION-based", "Results of an injected UNION SELECT shown on the page"),
   ("Blind: Boolean-based", "Infer data from true/false page differences"),
   ("Blind: Time-based", "Infer data from response delays (e.g. SLEEP)"),
   ("Out-of-band", "Data sent through another channel, e.g. DNS requests")],
  "Blind SQLi is slower but just as dangerous.")
M(2, "For a UNION-based injection to work, the injected SELECT must have:", ["The same number of columns and compatible data types as the original query", "Exactly one column", "No WHERE clause", "Encrypted columns"], 0,
  "Find the column count first with ORDER BY n or UNION SELECT NULL,NULL,...")
M(2, "Testers use  ' ORDER BY 3--  then  ' ORDER BY 4--  to:", ["Find the number of columns: the error appears when n exceeds the column count", "Sort results", "Delete rows", "Bypass WAFs"], 0,
  "If ORDER BY 4 errors but 3 works, the query has 3 columns.")
T(2, "Type a UNION payload (MySQL) to display the database version, assuming 2 columns and the second is displayed. Start with a single quote.",
  ["' union select null,@@version-- -", "' union select 1,@@version-- -", "' union select null,version()-- -", "' union select 1,version()-- -",
   "' union select null,@@version#", "' union select 1,@@version#", "' union select null,version()#", "' union select 1,version()#"],
  "@@version or version() return the MySQL version.", hint="' UNION SELECT ..., @@version-- -")
M(2, "In MySQL, which database holds metadata about all tables and columns?", ["information_schema", "mysql_meta", "sys_tables", "master"], 0,
  "Attackers query information_schema.tables and information_schema.columns to map the database.")
T(2, "Type the MySQL query fragment that lists table names from the current database (use information_schema).",
  ["select table_name from information_schema.tables where table_schema=database()",
   "select table_name from information_schema.tables where table_schema = database()"],
  "Often used inside a UNION payload.", hint="SELECT table_name FROM information_schema.tables WHERE ...")
M(2, "A page shows 'Welcome back' for  id=1 AND 1=1  and nothing for  id=1 AND 1=2 . This indicates:", ["Boolean-based blind SQL injection", "XSS", "No vulnerability", "Time-based only"], 0,
  "The page behaviour depends on the injected condition.")
M(2, "The payload  1' AND SLEEP(5)-- -  is used to test for:", ["Time-based blind SQLi in MySQL", "XSS", "CSRF", "DNS spoofing"], 0,
  "If the response takes ~5 seconds longer, the input is injectable.")
X(3, "Match the time-delay function to the database.",
  [("SLEEP(5)", "MySQL"), ("WAITFOR DELAY '0:0:5'", "Microsoft SQL Server"), ("pg_sleep(5)", "PostgreSQL"), ("dbms_lock.sleep(5)", "Oracle")],
  "Different databases also differ in string concatenation and comment syntax, which helps fingerprint the DB.")
M(3, "Second-order SQL injection occurs when:", ["Malicious input is stored safely but later used unsafely in another query", "Two databases are attacked", "The attack is run twice", "Only on login pages"], 0,
  "Example: registering username  admin'--  that breaks a later password-change query.")
M(2, "Stacked queries (e.g.  1; DROP TABLE users--) are possible only when:", ["The database API allows multiple statements in one call", "Always", "Never", "Only with UNION"], 0,
  "MSSQL commonly allows it; PHP mysqli_query does not by default.")
M(2, "Why is SQLi in an INSERT or UPDATE statement especially dangerous?", ["It can modify data, e.g. making your account an admin", "It only reads data", "It's always blocked", "It's harmless"], 0,
  "Testers must be careful: injecting into write queries can corrupt production data.")
M(3, "In MSSQL, xp_cmdshell can be abused after SQLi to:", ["Execute operating system commands", "Speed up queries", "Encrypt the DB", "Create indexes"], 0,
  "It's disabled by default; enabling it requires high privileges like sa.")
M(2, "SQL injection can occur through which inputs? ", ["Any input reaching a query: URL parameters, form fields, cookies and HTTP headers", "Only login forms", "Only URLs", "Only search boxes"], 0,
  "User-Agent and X-Forwarded-For headers logged into a DB are often overlooked.")

topic("sqlmap")
M(1, "sqlmap is:", ["An open-source tool that automates detecting and exploiting SQL injection", "A database GUI", "A port scanner", "A WAF"], 0,
  "Powerful but noisy. Use with care and only in scope.")
X(2, "Match the sqlmap option to its function.",
  [("-u", "Target URL"), ("--dbs", "List databases"), ("-D shop --tables", "List tables in database 'shop'"),
   ("-T users --dump", "Dump table contents"), ("--batch", "Use default answers, no prompts")],
  "Typical flow: find DBs, then tables, then dump only what's needed to prove impact.")
T(2, "Type the sqlmap command to list databases for http://target/item.php?id=1.",
  ["sqlmap -u \"http://target/item.php?id=1\" --dbs", "sqlmap -u http://target/item.php?id=1 --dbs", "sqlmap -u 'http://target/item.php?id=1' --dbs"],
  "Quote the URL so the shell doesn't interpret & or ?.")
T(2, "Type the sqlmap option that uses a saved Burp request file req.txt.", ["sqlmap -r req.txt"],
  "-r is handy for POST requests with cookies and headers.")
M(2, "sqlmap's --risk and --level options control:", ["How many and how aggressive the tests are", "Output colours", "Thread count", "Proxy settings"], 0,
  "Higher risk can include OR-based payloads that may modify data. Keep risk low on production.")
M(2, "sqlmap --os-shell attempts to:", ["Obtain an operating system shell via the SQL injection", "Open a SQL console only", "Scan ports", "Crack hashes"], 0,
  "Only use if RoE permits post-exploitation.")
M(2, "Why should testers avoid dumping full tables of real customer data?", ["It's unnecessary to prove impact and creates privacy and legal risk", "sqlmap can't do it", "It's too slow only", "Tables are encrypted"], 0,
  "Dump a few rows or just column names, then stop.")
OUT(2, "Interpret this sqlmap output.",
"""[INFO] GET parameter 'id' appears to be 'MySQL >= 5.0.12 AND time-based blind (query SLEEP)' injectable
[INFO] GET parameter 'id' is 'Generic UNION query (NULL) - 1 to 20 columns' injectable""",
  ["The id parameter is injectable via time-based blind and UNION techniques on MySQL", "No injection found", "The target is PostgreSQL", "Only XSS was found"], 0,
  "sqlmap confirms both technique and DBMS. Screenshot this for evidence.")

topic("Countermeasures")
M(1, "The BEST defence against SQL injection is:", ["Parameterised queries / prepared statements", "Hiding error messages", "Using a WAF only", "Blacklisting the word SELECT"], 0,
  "Prepared statements keep data separate from code, so input can never change query structure.")
S(2, "Which line correctly prevents SQL injection?",
  ["$q = \"SELECT * FROM users WHERE id = \" . $_GET['id'];",
   "$q = \"SELECT * FROM users WHERE id = '\" . addslashes($_GET['id']) . \"'\";",
   "$stmt = $pdo->prepare('SELECT * FROM users WHERE id = ?'); $stmt->execute([$_GET['id']]);",
   "$q = \"SELECT * FROM users WHERE id = \" . str_replace('OR','', $_GET['id']);"], [2],
  "Only the prepared statement with a bound parameter is safe. Escaping and blacklists can be bypassed.")
S(2, "Java: click the vulnerable line.",
  ["String id = request.getParameter(\"id\");",
   "Statement st = conn.createStatement();",
   "ResultSet rs = st.executeQuery(\"SELECT * FROM orders WHERE id=\" + id);",
   "while (rs.next()) { out.println(rs.getString(\"item\")); }"], [2],
  "Fix: PreparedStatement ps = conn.prepareStatement(\"SELECT * FROM orders WHERE id=?\"); ps.setInt(1, Integer.parseInt(id));", lang="java")
S(2, "Python: click the vulnerable line.",
  ["name = request.args.get('name')",
   "cur = db.cursor()",
   "cur.execute(f\"SELECT * FROM staff WHERE name = '{name}'\")",
   "rows = cur.fetchall()"], [2],
  "Fix: cur.execute(\"SELECT * FROM staff WHERE name = %s\", (name,)). f-strings and + concatenation are unsafe.", lang="python")
S(3, "Node.js: click the vulnerable line.",
  ["const id = req.query.id;",
   "const safe = await db.query('SELECT * FROM products WHERE id = $1', [id]);",
   "const sort = req.query.sort;",
   "const rows = await db.query('SELECT * FROM products ORDER BY ' + sort);"], [3],
  "Column names can't be parameterised, so the ORDER BY input must be checked against an allow-list of column names.", lang="javascript")
MS(2, "Which are valid defence-in-depth measures against SQLi? (Select all)",
  ["Least-privilege DB accounts (no DROP/admin rights for the web app)", "Input validation with allow-lists",
   "Generic error messages to users", "Showing full SQL errors to help users"], [0, 1, 2],
  "Detailed errors help attackers, not users.")
M(2, "Stored procedures prevent SQL injection only if:", ["They don't build dynamic SQL from input inside them", "They're written in uppercase", "They're encrypted", "Always"], 0,
  "A stored procedure that concatenates input into EXEC() is still injectable.")
M(2, "Why is a WAF NOT a complete fix for SQL injection?", ["Payloads can often be obfuscated to bypass WAF rules; the code is still vulnerable", "WAFs don't inspect HTTP", "WAFs only block XSS", "WAFs slow DBs"], 0,
  "WAFs are a useful temporary mitigation while the code is fixed.")
M(2, "ORMs (like Hibernate, SQLAlchemy, Django ORM) generally:", ["Use parameterised queries by default, but raw query functions can still be misused", "Are always vulnerable", "Remove the database", "Disable SQL"], 0,
  "Look for raw(), execute() or string-built queries in ORM code.")
M(2, "Escaping quotes (e.g. addslashes) is weaker than prepared statements because:", ["It can be bypassed in some encodings and doesn't protect numeric contexts", "It's slower", "It removes data", "It's deprecated in SQL"], 0,
  "In  WHERE id = $id  no quotes are needed, so escaping quotes does nothing.")
M(2, "Which OWASP resource gives developers specific SQLi defences?", ["OWASP SQL Injection Prevention Cheat Sheet", "OWASP Top 10 only", "OWASP ZAP", "OWASP Juice Shop"], 0,
  "The Cheat Sheet Series is the go-to for secure coding guidance.")

topic("Related injections & web basics")
M(2, "NoSQL injection (e.g. MongoDB) can bypass login with input like:", ["{\"username\":\"admin\",\"password\":{\"$ne\":null}}", "' OR 1=1--", "<script>alert(1)</script>", "../../etc/passwd"], 0,
  "$ne (not equal) makes the password check always true if the input is passed straight to the query.")
M(2, "Command injection differs from SQL injection because:", ["Input is executed by the operating system shell, not a database", "It only affects Windows", "It's not dangerous", "It needs a DB"], 0,
  "Payloads like ; id or && whoami chain extra commands.")
M(2, "LDAP injection targets:", ["Queries to directory services built from user input", "SQL databases", "DNS servers", "Wi-Fi"], 0,
  "Same root cause: mixing input with query syntax.")
M(1, "DVWA (Damn Vulnerable Web Application) is useful because:", ["It's a deliberately vulnerable app to legally practise SQLi, XSS and more at different security levels", "It's a WAF", "It's an exploit DB", "It's a cloud scanner"], 0,
  "Practise SQLi on DVWA's Low, Medium and High levels and read the source to see the fix.")
M(2, "Burp Suite helps SQL injection testing mainly by:", ["Intercepting and modifying requests, and replaying them with Repeater/Intruder", "Cracking hashes", "Scanning Wi-Fi", "Decompiling APKs"], 0,
  "You can test hidden parameters and headers that the browser UI never exposes.")
M(2, "Which famous breach involved SQL injection?", ["Heartland Payment Systems (2008), exposing ~130 million cards", "WannaCry (2017)", "Stuxnet (2010)", "Mirai botnet (2016)"], 0,
  "Albert Gonzalez's group used SQLi as the initial entry point.")
M(2, "Testing for SQLi with destructive payloads (DROP, DELETE) on production is:", ["Unacceptable unless explicitly authorised; use read-only proofs", "Recommended", "Required", "Harmless"], 0,
  "Prove impact with a version string or row count, not destruction.")
