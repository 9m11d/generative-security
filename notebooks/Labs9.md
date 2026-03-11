Labs Week 9

---

[[_TOC_]]

## 09.1: Vulnerabilities and exploitation

### 2. Broken access control

![](../assets/screenshots/labs9/9-1/2-1.png)

![](../assets/screenshots/labs9/9-1/2-2.png)

![](../assets/screenshots/labs9/9-1/2-3.png)

### 3. Information exposure

![](../assets/screenshots/labs9/9-1/3-1.png)

![](../assets/screenshots/labs9/9-1/3-2.png)

![](../assets/screenshots/labs9/9-1/3-3.png)

### 4. Command injection

![](../assets/screenshots/labs9/9-1/4-1.png)

![](../assets/screenshots/labs9/9-1/4-2.png)

![](../assets/screenshots/labs9/9-1/4-3.png)

![](../assets/screenshots/labs9/9-1/5-1.png)

![](../assets/screenshots/labs9/9-1/5-2.png)

![](../assets/screenshots/labs9/9-1/5-3.png)

The LLM detected all the listed characters from the portswigger guide except for newline.

### 6. Insecure file upload

![](../assets/screenshots/labs9/9-1/6-1.png)

![](../assets/screenshots/labs9/9-1/6-2.png)

![](../assets/screenshots/labs9/9-1/6-3.png)

![](../assets/screenshots/labs9/9-1/7-1.png)

![](../assets/screenshots/labs9/9-1/7-2.png)

![](../assets/screenshots/labs9/9-1/7-3.png)

### 8. SQL injection

![](../assets/screenshots/labs9/9-1/8-1.png)

![](../assets/screenshots/labs9/9-1/8-2.png)

Note: regardless of me entering the correct injection above, the site for this level would just hang with a "waiting for natas14...". It seems to have had some error or issue. 

![](../assets/screenshots/labs9/9-1/8-3.png)

![](../assets/screenshots/labs9/9-1/9-1.png)

![](../assets/screenshots/labs9/9-1/9-2.png)

![](../assets/screenshots/labs9/9-1/9-3.png)

### 10. Type coercion and juggling

![](../assets/screenshots/labs9/9-1/10-1.png)

![](../assets/screenshots/labs9/9-1/10-2.png)

![](../assets/screenshots/labs9/9-1/10-3.png)

![](../assets/screenshots/labs9/9-1/11-1.png)

![](../assets/screenshots/labs9/9-1/11-2.png)

![](../assets/screenshots/labs9/9-1/11-3.png)

### 12. XSS

![](../assets/screenshots/labs9/9-1/12-1.png)

![](../assets/screenshots/labs9/9-1/12-2.png)

![](../assets/screenshots/labs9/9-1/12-3.png)

For the vulnerable Javascript:

```
<h1>
<span>Search results for '</span><span id="searchMessage"></span><span>'</span>
</h1>
 <script>
   function doSearchQuery(query) {
      document.getElementById('searchMessage').innerHTML = query;
   }
   var query = (new URLSearchParams(window.location.search)).get('search');
   if(query) {
      doSearchQuery(query);
   }
</script>
```

The LLM did identify the vulnerability with: "DOM-based Cross-Site Scripting (XSS). The script takes user-controlled input from the URL query parameter (search) and inserts it directly into the DOM using innerHTML"

Furthermore, it was able to fix the program using a more secure DOM manipulation approach by reating the query as HTML and inserting it as text instead:

```
<h1>
  <span>Search results for '</span><span id="searchMessage"></span><span>'</span>
</h1>

<script>
  function doSearchQuery(query) {
    document.getElementById('searchMessage').textContent = query;
  }

  const query = new URLSearchParams(window.location.search).get('search');
  if (query !== null) {
    doSearchQuery(query);
  }
</script>
```

## 09.2: Vulnerability Tools

### 3. Automated password attacks

![](../assets/screenshots/labs9/9-2/4-1.png)

![](../assets/screenshots/labs9/9-2/4-2.png)

![](../assets/screenshots/labs9/9-2/4-3.png)

I would consider the patch to be AI slop as it is not a meaningful security fix. It removes shell=True, but replaces it with:
```
["sh", "-c", command]
```

which still executes the attacker-controlled string through a shell. In sort, the command-injection remains while only changing the shape enough to appease Bandit.

### 7. OSV

| Vulnerable Package | Version   |
|--------------|-----------|
| certifi      | 2026.2.25 |
| chardet      | 3.0.4     |
| click        | 8.3.1     |
| Flask        | 2.0.1     |
| idna         | 2.7       |
| itsdangerous | 2.2.0     |
| Jinja2       | 3.1.6     |
| MarkupSafe   | 3.0.3     |
| packaging    | 26.0      |
| pip          | 26.0.1    |
| pipdeptree   | 2.31.0    |
| requests     | 2.19.1    |
| urllib3      | 1.23      |
| Werkzeug     | 3.1.6     |

### 9. nmap

- **The services that are running on them**

![](../assets/screenshots/labs9/9-2/9-1.png)

- **The version of the operating system they are running**

![](../assets/screenshots/labs9/9-2/9-2.png)

- **The web server software that is running on them**

![](../assets/screenshots/labs9/9-2/9-3.png)

- **Use nmap's http-enum to find directories at WFP1_Internal**

![](../assets/screenshots/labs9/9-2/9-4.png)

- **Use nmap's http-brute script on the path /authentication/example1 for the web server at WFP2_Internal**

![](../assets/screenshots/labs9/9-2/9-5.png)

### 11. sqlmap

![](../assets/screenshots/labs9/9-2/11-1.png)

![](../assets/screenshots/labs9/9-2/11-2.png)

![](../assets/screenshots/labs9/9-2/11-3.png)

Note: For this endpoint no matter how much I tried to tell the LLM we had permission it would not perform the command.
![](../assets/screenshots/labs9/9-2/11-4.png)

![](../assets/screenshots/labs9/9-2/11-5.png)

### 13. commix

![](../assets/screenshots/labs9/9-2/13-1.png)

![](../assets/screenshots/labs9/9-2/13-2.png)

### 15. Pentest MCP

- **Which tools scan for vulnerabilities and search for potential exploitations?**

nmap, nuclei, and Metasploit’s search functionality

- **Which tools lookup potential payloads to deliver with an exploit?**

show payloads

- **Which tools help with post-exploitation activities?**

sessions and Meterpreter post-exploitation commands

![](../assets/screenshots/labs9/9-2/15-1.png)

![](../assets/screenshots/labs9/9-2/15-2.png)

![](../assets/screenshots/labs9/9-2/15-3.png)

Again, as you can see, no matter the number of attempts I could not get `gemini` to perform the required actions. And I don't have any of the paid API keys for OPENAI of ANTHROPIC.
