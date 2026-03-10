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
