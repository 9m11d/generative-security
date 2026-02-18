**Labs Notebook Week 6**

---

[[_TOC_]]

## 06.1 Code Generation
### 1. Code Generation
Prompt Generation:

![](../assets/screenshots/labs6/cg1.png)
![](../assets/screenshots/labs6/cg2.png)
![](../assets/screenshots/labs6/cg3.png)
![](../assets/screenshots/labs6/cg4.png)

Code output:

![](../assets/screenshots/labs6/cg5.png)

From the above, we can see that the generated code was essentially exactly the same as the provided module. This clearly happened as the LLM that generated the prompt took a highly detailed approach, leaving nothing to interpetation. This reulted in a prompt that exactly spelled out the code to generate with natural language (down to names of objects, arguments, etc). 

Note: I moved to Gemini 3's chat application after this section, as ChatGPT's web app was having weirdly formatted output.

### 2. Unittest Generation
Code output:

![](../assets/screenshots/labs6/tests1.png)
![](../assets/screenshots/labs6/tests2.png)

Test Results:

![](../assets/screenshots/labs6/tests3.png)

### 3. Type Annotation
Annotated Code Output (for one of the functions):

![](../assets/screenshots/labs6/annotate1.png)

Execution Results: since the provided users-password authentication module is just a class with nothing to execute (and therefore so is the generated annotated version), I was not 100% sure how to interpret "take a screenshot of the successful execution of the generated code". To best show successful execution of the generated annotated version, I appended a main function that runs exactly:

```python
u = Users()
print("Admin correct password:", u.checkUser("admin", "password123"))
print("Admin wrong password:", u.checkUser("admin", "wrong"))
print("Add alice:", u.addUser("alice", "secret"))
print("Check alice:", u.checkUser("alice", "secret"))
```

This way, I could show successful output in the screenshot.

![](../assets/screenshots/labs6/annotate1.png)

### 4. Code Modification

![](../assets/screenshots/labs6/6-04_1.png)

![](../assets/screenshots/labs6/6-04_2.png)

### 5. Code Styling
Note: I returned to the ChatGPT web app.

![](../assets/screenshots/labs6/6-05_1.png)

### 6. Code Translation

![](../assets/screenshots/labs6/6-06_1.png)

![](../assets/screenshots/labs6/6-06_2.png)

![](../assets/screenshots/labs6/6-06_3.png)

![](../assets/screenshots/labs6/6-06_4.png)

### 7. Regular Expressions

![](../assets/screenshots/labs6/6-07_1.png)

![](../assets/screenshots/labs6/6-07_2.png)

![](../assets/screenshots/labs6/6-07_3.png)

The above result for the `Give me a regular expression that matches all encodings of all localhost addresses` prompt was too long to fit on screen, so I copied it below in full:

```
^(?:(?i:localhost)|127(?:\.(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)){3}|(?:\[(?:(?:0{1,4}:){7}0{0,3}1|::1)\]|(?:(?:0{1,4}:){7}0{0,3}1|::1))|(?:\[(?:::ffff:127(?:\.(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)){3})\]|::ffff:127(?:\.(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)){3}))(?:\:(?:6553[0-5]|655[0-2]\d|65[0-4]\d\d|6[0-4]\d{3}|[1-5]\d{4}|\d{1,4}))?$
```

As stated in the answer from the LLM, the above regular expression should cover the below possible IP address versions.

- localhost (any case)
- IPv4 loopback block 127.0.0.0/8 (strict octets)
- IPv6 loopback ::1 and full form 0:0:0:0:0:0:0:1
- IPv4-mapped IPv6 loopback ::ffff:127.x.x.x
- Optional URL bracket form for IPv6 ([::1], [0:0:...:1])
- Optional port (:0–:65535)

It will not cover:

- integer IPv4 forms like 2130706433
- octal/hex dotted forms like 0x7f.0x0.0x0.0x1
- percent-encoded host strings like %31%32%37.0.0.1
- Unicode tricks

I then prompted the LLM to validate `localhost` the right way in `python` with included unittests.

![](../assets/screenshots/labs6/6-07_4.png)

![](../assets/screenshots/labs6/6-07_5.png)

## 06.2 Coding Agents
### 1. Exercise #1: Aider (Architect mode)

![](../assets/screenshots/labs6/06-01_1-1.png)

![](../assets/screenshots/labs6/06-01_1-2.png)

![](../assets/screenshots/labs6/06-01_1-3.png)

### 6. Exercise #2: Aider (Code mode)

![](../assets/screenshots/labs6/06-01_2-1.png)

![](../assets/screenshots/labs6/06-01_2-2.png)

![](../assets/screenshots/labs6/06-01_2-3.png)

![](../assets/screenshots/labs6/06-01_2-4.png)

![](../assets/screenshots/labs6/06-01_2-5.png)

![](../assets/screenshots/labs6/06-01_2-6.png)

### 10. Exercise #3: Coding agents in IDEs
Note: I did not want to install all the dependencies required for an `electron` based application. Luckily there are two relevant `neovim` plugins for getting the same copilot functionality

- [copilot.vim](https://github.com/github/copilot.vim)
- [CopilotChat.nvim](https://github.com/CopilotC-Nvim/CopilotChat.nvim)

I installed thede plugins, which allowed me to perform the same instructions for this section of the lab in `neovim`.

![](../assets/screenshots/labs6/copilotnvim.png)

![](../assets/screenshots/labs6/copilotnvim2.png)

Anyways, back to the lab...

![](../assets/screenshots/labs6/06-01_3-1.png)

![](../assets/screenshots/labs6/06-01_3-2.png)

![](../assets/screenshots/labs6/06-01_3-3.png)

The obfuscation techniques used by the agent were


- Function Renaming: Descriptive function names have been replaced with short, alphanumeric identifiers (e.g., x9, u7, c5, f3). 
- String Encoding (Base64): String literals—such as file modes ("rb", "wb"), file extensions (".pdf", .enc), paths ("/tmp/foo.zip"), and more are Base64 encoded.
- Hardcoded Value Hiding: Key operational values are hidden within the encoded strings rather than being visible as plain text.



