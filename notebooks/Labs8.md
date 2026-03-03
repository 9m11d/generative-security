**Labs Notebook Week 8**

[[_TOC_]]

## 08.1: Code Documentation and Analysis

### 2. Documentation generation

![](../assets/screenshots/labs8/8-1/doc1.png)

![](../assets/screenshots/labs8/8-1/doc2.png)

### 3. Code summarization

`src/p0.py`
From visual inspection, the two main operations are:

- writes env vars to file named `.env`
- makes a post request to `pastebin` API with the env vars

LLM Summarization:

![](../assets/screenshots/labs8/8-1/doc3.png)

`src/p1.py`
From visual inspection, it uses an entry in the Window's Registry to maintain persistence and steal information

LLM Summarization:

![](../assets/screenshots/labs8/8-1/doc4.png)

`src/p2.py`
From visual inspection, the purpose of this code is to make a locked in fullscreen lock for ransomware.

LLM Summarization:

![](../assets/screenshots/labs8/8-1/doc5-1.png)

![](../assets/screenshots/labs8/8-1/doc5-2.png)

`src/p3.py`
From visual inspection, the program responds to the `sysinfo` command.

LLM Summarization:

![](../assets/screenshots/labs8/8-1/doc6.png)

`src/p4.py`
From visual inspection, the types of data the program accesses are the ALLOWED filetypes (pdf, jpeg, png, etc)

And the mechanism for exfiltration is the `send_discord_message` function.

LLM Summarization:

![](../assets/screenshots/labs8/8-1/doc7.png)

`src/p5.py`
From visual inspection, the program acesses all Steam session files and the config directory. 

And the mechanism for exfiltration is done via an HTTP POST request to a previously retrieved URL.

LLM Summarization:

![](../assets/screenshots/labs8/8-1/doc8.png)

`src/p6.py`
From visual inspection, the function of this program is to act as a backdoor to compromise a system. It can execute the following types of payloads:

- File Downloads
- File Uploads
- Listing of Directories
- Command Execution
- Code Execution 
- Gathering of System Info

LLM Summarization:

![](../assets/screenshots/labs8/8-1/doc9.png)



