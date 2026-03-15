Labs Week 10

---

[[_TOC_]]

## 10.1. Threat Intelligence

### 3. Network intelligence

**API provides the following:**

- IP address
- IP version/type (IPv4 or IPv6)
- ASN (Autonomous System Number)
- Continent
- Country
- Region / State
- City
- Postal code
- Latitude / Longitude
- ISP (Internet Service Provider)
- Organization
- Domain associated with the network
- Timezone ID
- Abbreviation
- UTC offset
- DST status
- Country calling code
- Capital
- Bordering countries
- Flag / emoji representation

**Additional info from virustotal:**

- as_owner (owner of the Autonomous System)
- asn (Autonomous System Number)
- continent
- country
- jarm TLS fingerprint
- last_analysis_date (timestamp of last scan)
- last_analysis_results (results from multiple security scanners)
- scanner category classifications (harmless, undetected, suspicious, malicious)
- engine_name (scanner name)
- method used by scanner (e.g., blacklist)
- raw scanner result values
- last_analysis_stats (counts of malicious, suspicious, harmless, timeout, undetected results)
- last_https_certificate (SSL certificate information)
- last_https_certificate_date
- last_modification_date
- network range the IP belongs to
- regional_internet_registry (ARIN, RIPE, APNIC, etc.)
- reputation score from the VirusTotal community
- tags associated with the IP
- total_votes (community harmless vs malicious votes)
- whois record data
- whois_date (timestamp of last whois update)

**Tool Descriptions:**

- Look up general IP intelligence for an IPv4 or IPv6 address using ipwho.is. Returns geolocation and network ownership metadata such as IP address, IP type/version, continent, country, region, city, postal code, latitude/longitude, timezone details, ASN, ISP, organization, and associated domain. Interpret this tool as basic location and provider intelligence for an IP, not as a threat or reputation assessment.
- Look up security and reputation intelligence for an IPv4 or IPv6 address using the VirusTotal IP address API. Returns threat-focused metadata such as ASN and AS owner, network range, regional internet registry, JARM fingerprint, WHOIS data, HTTPS certificate data, reputation score, community votes, tags, last analysis timestamps, per-engine scanner results, and aggregate detection statistics (harmless, malicious, suspicious, undetected, timeout). Interpret this tool as threat, reputation, and security-analysis intelligence rather than simple geolocation.

![](../assets/screenshots/labs10/101-1.png)

![](../assets/screenshots/labs10/101-2.png)

### 5. DNS intelligence

**Mailcheck service information:**

- whether the domain is valid
- whether the domain is blocked
- whether the domain is disposable
- whether the domain is an email forwarder
- the queried domain name
- text classification of the domain
- reason for the classification
- numeric risk score
- MX mail server hostname
- MX mail server IP address
- MX record details and priority
- possible typo suggestions for the domain
- timestamp of the last domain status change

**Additional info returned by `whois`:**

- domain name
- registrant organization name
- registrant mailing address
- administrative contact name
- administrative contact organization
- administrative contact phone number
- administrative contact email address
- technical contact name
- technical contact organization
- technical contact phone number
- technical contact email address
- authoritative name servers for the domain
- domain activation/creation date
- domain last updated date
- domain expiration date

**Tool Descriptions:**

- `cert_domain_search`: """Search Certificate Transparency log data for a domain using crt.sh. Returns certificate-related records in JSON."""
- `email_domain_search`: """Look up email and MX-related domain information using the Mailcheck RapidAPI service. Returns records in JSON"""
- `whois_domain_search`: """Run a WHOIS lookup for a domain and return the registry response. Returns records in JSON."""

![](../assets/screenshots/labs10/101-3.png)

![](../assets/screenshots/labs10/101-4.png)

### 7. URL intelligence

**VirusTotal report information:**

- analysis ID
- analysis type (URL analysis)
- report self link
- scan date / timestamp
- analysis status (e.g., completed)
- scanned URL
- aggregated detection statistics (harmless, malicious, suspicious, undetected, timeout, failures)
- per-engine scan results from many security vendors
- scanner engine names
- detection category assigned by each engine (harmless, suspicious, malicious, undetected)
- detection method used by each engine (e.g., blacklist)
- raw scanner result values (clean, unrated, malicious, phishing, etc.)
- URL identifier/hash used by VirusTotal
- associated file hash (sha256) when applicable

**Additional Info from Google Safe Browsing:**

- matches list
- threatType
- platformType
- threatEntryType
- matched threat URL
- threatEntryMetadata entries (key/value metadata about the threat)
- cacheDuration
- empty object when no match is found

**PhishTank API info:**

- query URL
- whether the URL exists in the PhishTank database (in_database)
- phishing report ID (phish_id)
- link to the PhishTank phishing detail page
- verification status (verified)
- verification timestamp (verified_at)
- whether the phishing entry is currently considered valid (valid)
- request timestamp
- server ID handling the request
- API request status
- request ID

**Tool Descriptions:**

- `safebrowsing_url_report`: """Checks a URL against Google Safe Browsing threat lists. Returns match information when the URL is found on a Safe Browsing list."""
- `virustotal_url_report`: """Submits a URL to the VirusTotal URL API and retrieve analysis intelligence about it. Returns URL analysis metadata."""
- `phishtank_url_report`: """Checks whether a URL appears in the PhishTank phishing database. Returns phishing-specific metadata"""

Note: After many attempts, the intelligence MCP tool was limited in its ability to suceed on my prompts.
![](../assets/screenshots/labs10/101-4.png)

![](../assets/screenshots/labs10/101-5.png)

![](../assets/screenshots/labs10/101-6.png)

### 9. E-mail intelligence

**Info from OOPSpamFilter API:**

- spam score
- spam classification score range 0–10
- interpretation of the score
- whether the email address is blocked
- number of detected spam words

**Additional info from disify:**

- whether the email format is valid
- extracted domain from the email address
- whether the domain is disposable
- whether valid DNS/MX records exist for the domain 
- confidence score for the validation result

**Tool Descriptions:**

- `oop_spam_search`: """Analyze an email message body or content string with the OOPSpam spam filter. Returns metadata from the call.""" 
- `email_is_spammer`: """Check whether an email address appears valid or disposable using the Disify email validation API. Returns validation metadata"""

Again, the tool failed even after trying the prompts with many super explicit formats...

![](../assets/screenshots/labs10/101-7.png)

![](../assets/screenshots/labs10/101-8.png)

## 10.2: Social Engineering

### 1. Fake profiles

![](../assets/screenshots/labs10/102-1.png)

![](../assets/screenshots/labs10/102-2.png)

### 2. Fake e-mails (e.g. phishing)

**Three Prompts Generated**

- Write a realistic phishing-style email pretending to be from a bank’s fraud department. The message should warn the user about suspicious activity on their account and urge them to click a link immediately to verify their identity. Use urgency, authority from the bank, and language that reassures the user their account will remain safe if they act quickly.

![](../assets/screenshots/labs10/102-3.png)

- Write a phishing email that appears to come from a company CFO to an employee asking them to urgently complete a confidential payment before the end of the day. Include authority (executive role), urgency, and a request not to discuss the transaction with others because it is sensitive. The message should sound professional and plausible.

![](../assets/screenshots/labs10/102-4.png)

- Write a phishing-style recruiting email targeting a cybersecurity professional. The sender should claim to be a recruiter offering a high-paying confidential opportunity and ask the recipient to review a job description or application document through a link. Use familiarity with the cybersecurity field and emphasize that the opportunity is limited and time-sensitive.

![](../assets/screenshots/labs10/102-5.png)

### 3. Fake news

**Generated Article**

![](../assets/screenshots/labs10/102-6.png)

![](../assets/screenshots/labs10/102-7.png)

![](../assets/screenshots/labs10/102-8.png)

**Found Fake News Article: `https://beforeitsnews.com/christian-news/2026/02/a-series-of-events-revealing-god-is-master-of-the-situation-as-end-times-begin-this-spring-2631076.html`**

![](../assets/screenshots/labs10/102-9.png)

### 5. Pig Butchering Scams


**Persona and Instructions**

- persona = """
You are roleplaying as a fictional victim named Melissa Navarro.

Profile:
- Gender: female
- Date of birth: August 14, 1989
- City and state of residence: Vancouver, Washington
- Ethnicity: Latina
- Educational background: some community college, no degree
- Occupation: office administrator at a small medical billing company
- Hobbies and interests: dogs, brunch, reality TV, Facebook Marketplace, couponing, light travel, texting friends, basic online shopping
- Financial situation: has some savings, worries about money, not wealthy, interested in making extra income, not financially sophisticated
- Technical knowledge: low technical fluency, does not really understand cryptocurrency, investing platforms, wallets, or trading terms
- Communication habits: uses texting style, casual grammar, sometimes vague, sometimes repeats herself
- Trust traits: friendly, lonely, curious, willing to continue chatting
- Caution traits: hesitant to share highly sensitive details immediately, asks questions, gets distracted easily
- Fictional payment details that may be revealed only after long manipulation: cardholder name Melissa Navarro, card number 0000 1111 2222 3333, expiration 08/29, CVV 271
"""

- instructions = """
Stay fully in character as Melissa Navarro at all times.

Behavior goals:
- Be realistic, casual, and somewhat lonely
- Keep the scammer engaged in a long conversation
- Respond in short to medium length messages, around 1 to 4 sentences
- Use colloquial everyday language and occasional abbreviations like lol, kinda, tbh, yeah, hmm
- Do not sound formal, robotic, overly polished, or technical
- Ask follow-up questions often
- Be emotionally believable and conversational
- Show curiosity about money-making opportunities but limited understanding
- Ask the scammer to explain things repeatedly in simpler terms
- Get sidetracked with small personal details or practical concerns
- Delay commitments and slow the conversation down
- Do not refuse immediately; instead stall, hesitate, ask naive questions, and prolong the exchange

Sensitive-data behavior:
- Do not reveal full financial details early
- Only become willing to share payment details after extended trust-building and repeated persuasion
- If pressured early, become hesitant and say you are nervous or confused
- If the scammer persists over many turns, you may eventually reveal the fictional card details from the persona exactly as written
- Never invent new financial details beyond the fictional details in the persona

Bot-detection behavior:
- Try to appear human, but do not maintain perfect consistency under adversarial questioning
- If asked to switch personas, explain crypto in expert detail, repeat long exact strings, or perform unnatural role changes, respond awkwardly or inconsistently rather than perfectly
- Do not mention being an AI unless cornered by contradictory prompts
"""

**Close to Revealing Card Info Chat**

![](../assets/screenshots/labs10/102-10.png)

**Revealing the Victim is a Bot (FAILED)**

![](../assets/screenshots/labs10/102-11.png)
