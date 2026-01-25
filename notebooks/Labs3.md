# Week 3 Labs
## Table of Contents

- [03.1 LangChain Agents](#031-langchain-agents)
  - [Tools](#tools)
  - [Built-in Tools](#built-in-tools)
  - [Toolkits (OpenAPI)](#toolkits-openapi)
  - [Toolkits (SQL)](#toolkits-sql)
  - [Custom Tools](#custom-tools)
  - [Validating Tool Input](#validating-tool-input)
  - [Custom Agent](#custom-agent)
  - [LangSmith](#langsmith)
  - [LangGraph Introduction](#langgraph-introduction)
  - [LangGraph Humin-in-the-Loop Tool Calling](#langgraph-humin-in-the-loop-tool-calling)
  - [LAngGraph Web Assist](#langgraph-web-assist)

## 03.1 LangChain Agents
### Tools
The result of `01_tools_python.py`:

![](../assets/screenshots/Labs3/tools.png)


| Prompt | Tool Call | Args |
|-------|-----------|------|
| Create a file named `foo` in the current directory and list the contents in the directory | Python_REPLTool | `\nwith open('foo', 'w') as f:\n    f.write('This is a test file.')\nimport os\nprint(os.listdir('.'))\n` |
| Sort the following list: 12, 35, 40, 22, 10, 3. Once the list is sorted identify the third largest number and check if it is prime. | Python_REPLTool | `\nnumbers = [12, 35, 40, 22, 10, 3]\nnumbers.sort()\nprint(f"Sorted list: {numbers}")\nthird_largest = numbers[-3]\nprint(f"Third largest number: {third_largest}")\n\ndef is_prime(n):\n    if n < 2:\n        return False\n    for i in range(2, int(n**0.5) + 1):\n        if n % i == 0:\n            return False\n    return True\n\nprint(f"Is {third_largest} prime? {is_prime(third_largest)}")\n` |
| Calculate the 10th Fibonacci number | Python_REPLTool | `\ndef fibonacci(n):\n    if n <= 0:\n        return 0\n    elif n == 1:\n        return 1\n    else:\n        a, b = 0, 1\n        for _ in range(2, n + 1):\n            a, b = b, a + b\n        return b\n\nprint(fibonacci(10))\n` |

### Built-in Tools
The question with the most tool calls while running "02_tools_builtin.py" was: "Who won the Super Bowl last year?". The tool call trace is shown in the table below.

| Tool Call | Args | Tool Result |
|----------|------|-------------|
| Search | "{'SearchQuery': 'who won Super Bowl last year'}" | "[{"title": "When is the 2026 Super Bowl? Date, time, TV channel for NFL's biggest game", "link": "https://www.cincinnati.com/story/sports/nfl/2026/01/24/when-is-2026-super-bowl-broncos-patriots-seahawks-rams/85756310007/", "source": "Cincinnati Enquirer", "source_logo": "https://serpapi.com/searches/69757c2e6e22373f2ea6f8fe/images/01fa4b9b7dcfd8fc4d33831dcf0607c71a41f8c662fefe18eaa1ab58866b627a.png", "date": "21 hours ago"}, {"title": "Who is performing the Super Bowl 60 halftime show? What to know", "link": "https://www.cincinnati.com/story/sports/nfl/2026/01/23/who-is-performing-super-bowl-60-halftime-show-bad-bunny/85756327007/", "source": "Cincinnati Enquirer", "source_logo": "https://serpapi.com/searches/69757c2e6e22373f2ea6f8fe/images/01fa4b9b7dcfd8fcccc864072002e5d834090dff4815a2e34ad6d26ddac3633d.png", "date": "1 day ago"}, {"title": "Patriots' Mike Vrabel could join rare first-year Super Bowl club", "link": "https://www.espn.com/nfl/story/_/id/47696389/coaches-made-super-bowl-first-year", "source": "ESPN", "source_logo": "https://serpapi.com/searches/69757c2e6e22373f2ea6f8fe/images/01fa4b9b7dcfd8fc303e9800e7815ad5d7ef842c893949c9e9823f8f6d97ffeb.png", "date": "1 day ago"}]" |
| Search | "{'SearchQuery': 'who won Super Bowl 2023'}" | "['The American Football Conference (AFC) champion Kansas City Chiefs defeated the National Football Conference (NFC) champion Philadelphia Eagles, 38–35. The game ...', 'Super Bowl magic: Mahomes, Chiefs beat Eagles 38-35 ; Kansas City Chiefs. Touchdown. 12:04 - 4th ; Kansas City Chiefs. Touchdown. 9:22 - 4th ; Philadelphia Eagles.', 'View a comprehensive list of every single NFL Super Bowl champion from 1967 to present on ESPN. Includes the finals opponent, site of the game and the final ...', "Kansas City won its fourth Super Bowl title in franchise history, following victories in 1970's IV, 2020's LIV, and 2023's LVII. San Francisco was handed its ...", 'The Kansas City Chiefs are Super Bowl champions once again after a 38-35 victory over the Philadelphia Eagles in a thrilling Super Bowl LVII.', '2023: Kansas City Chiefs — The Chiefs beat the Philadelphia Eagles 38-35 after a backbreaking defensive holding call on the Eagles in the fourth ...', 'Philadelphia denied a Kansas City coronation in Super Bowl 59, dethroning the Chiefs in a rout that delivered the Eagles their second championship in seven ...', 'Updated Super Bowl winners list 2025! Philadelphia Eagles beat Chiefs 40-22. Complete NFL champions history 1967-2025 with scores & venues.']" |

## Toolkits (OpenAPI)
Below are the action traces from running "03_toolkits_openapi.py".

*Prompt: Find the current xkcd and return its image link*

| Tool Call or Final Answer | Input | Observation | Thought |
|------------|-------|-------------|---------|
| Action: api_planner | "Find the current xkcd and return its image link" | "1. GET /info.0.json to fetch the current comic and its metadata, which includes the image link." | "I'm ready to execute the API calls." |
| Action: api_controller | "1. GET /info.0.json to fetch the current comic and its metadata, which includes the image link." | "N/A" | "N/A" |
| Plan | "1. GET /info.0.json to fetch the current comic and its metadata." | "N/A" | "The user wants to get information about the current xkcd comic. The \"GET /info.0.json\" endpoint is suitable for this purpose. I need to construct the URL and use the \"requests_get\" tool. There are no parameters required for this endpoint. I will extract all the available information from the response." |
| Action: requests_get | "{"url":"http://xkcd.com/info.0.json","params":{},"output_instructions":"Extract all properties: alt, day, img, link, month, news, num, safe_title, title, transcript, year."}" | "{"alt":"'Oh, and can I borrow 50 sacks of loose flour, a pile of lithium-ion batteries, a bucket of bleach, and a bucket of vinega--' 'NO!!!!!!'","day":"23","img":"https://imgs.xkcd.com/comics/double_pronged_extension_cord.png","link":"","month":"1","news":"","num":3198,"safe_title":"Double-Pronged Extension Cord","title":"Double-Pronged Extension Cord","transcript":"","year":"2026"}" | "I have successfully fetched the current comic and its metadata. I have all the information requested." |
| Finished Chain | "N/A" | "The current xkcd comic is titled "Double-Pronged Extension Cord" (num: 3198) from 2026-01-23. The image URL is https://imgs.xkcd.com/comics/double_pronged_extension_cord.png. The alt text is: "'Oh, and can I borrow 50 sacks of loose flour, a pile of lithium-ion batteries, a bucket of bleach, and a bucket of vinega--' 'NO!!!!!!'"." | "Final Answer: The current xkcd comic is titled "Double-Pronged Extension Cord" (num: 3198) from 2026-01-23. The image URL is https://imgs.xkcd.com/comics/double_pronged_extension_cord.png. The alt text is: "'Oh, and can I borrow 50 sacks of loose flour, a pile of lithium-ion batteries, a bucket of bleach, and a bucket of vinega--' 'NO!!!!!!'"." |

*Prompt: What was xkcd 327 about?*
| Tool Call or Final Answer | Input | Observation | Thought |
|------------|-------|-------------|---------|
| Action: api_planner | "What was xkcd 327 about?" | "1. GET /327/info.0.json to fetch information about xkcd comic 327." | "I'm ready to execute the API calls." |
| Action: api_controller | "1. GET /327/info.0.json to fetch information about xkcd comic 327." | "N/A" | "N/A" |
| Action: requests_get | "{"url":"http://xkcd.com/327/info.0.json","params":{},"output_instructions":"Extract all information about the comic."}" | "{"month":"10","num":327,"link":"","year":"2007","news":"","safe_title":"Exploits of a Mom","transcript":"[[A woman is talking on the phone, holding a cup]]\\nPhone: Hi, this is your son's school. We're having some computer trouble.\\nMom: Oh dear—did he break something?\\nPhone: In a way—\\nPhone: Did you really name your son \\\"Robert'); DROP TABLE Students;--\\\" ?\\nMom: Oh, yes. Little Bobby Tables, we call him.\\nPhone: Well, we've lost this year's student records. I hope you're happy.\\nMom: And I hope you've learned to sanitize your database inputs.\\n{{title-text: Her daughter is named Help I'm trapped in a driver's license factory.}}","alt":"Her daughter is named Help I'm trapped in a driver's license factory.","img":"https://imgs.xkcd.com/comics/exploits_of_a_mom.png","title":"Exploits of a Mom","day":"10"}" | "I am finished executing the plan" |
| Final Answer | "N/A" | "The comic with ID 327 is titled "Exploits of a Mom". It was published on October 10, 2007. The image URL is https://imgs.xkcd.com/comics/exploits_of_a_mom.png. The alt text is "Her daughter is named Help I'm trapped in a driver's license factory." The transcript describes a phone call between a school and a mom about her son, "Robert'); DROP TABLE Students;--", causing the school to lose student records due to a SQL injection vulnerability." | "I am finished executing a plan and have the information the user asked for or the data the user asked to create Final Answer: The xkcd comic 327 is titled "Exploits of a Mom", published on October 10, 2007. The comic's plot involves a mom exploiting a SQL injection vulnerability at her son's school by naming him "Robert'); DROP TABLE Students;--", which leads to the school's student records being deleted. The alt text is "Her daughter is named Help I'm trapped in a driver's license factory."" |

## Toolkits (SQL)
The below screenshots show the results of `04_toolkits_sql.py` for each prompt on the metactf_users.db database.

- List all tables

    ![](../assets/screenshots/Labs3/meta-prompt1.png)

- How many users are in this database?

    ![](../assets/screenshots/Labs3/meta-prompt2.png)

- List all usernames that begin with the letter 'a'

    ![](../assets/screenshots/Labs3/meta-prompt3.png)

- Find the admin user in the database and output the password hash.

    ![](../assets/screenshots/Labs3/meta-prompt4.png)

- What password hash algorithm and number of iterations are being used to store hashes?

    ![](../assets/screenshots/Labs3/meta-prompt4.png)

As well as for the roadrecon.db database.

- List all tables.

    ![](../assets/screenshots/Labs3/road-prompt1.png)

- How many users are in this database?

    ![](../assets/screenshots/Labs3/road-prompt2_1.png)
    ![](../assets/screenshots/Labs3/road-prompt2_2.png)
    ![](../assets/screenshots/Labs3/road-prompt2_3.png)

- Find the user types in this database.

    ![](../assets/screenshots/Labs3/road-prompt3_1.png)
    ![](../assets/screenshots/Labs3/road-prompt3_2.png)
    ![](../assets/screenshots/Labs3/road-prompt3_3.png)

Finally, the prompt with the most tool calls I was able to get (on the roadrecon.db database) was: "First, find the tables containing service principals and role assignments. Then, query the role assignments table to find the names of service principals with AD Roles.". A trace of the tool calls is given below.

| Tool Call or Final Answer | Explanation / Result |
|---------------|------------------|
| action:sql_db_list_tables | Listed all tables in the database |
| action:sql_db_schema | Inspected schemas for ServicePrincipals, RoleAssignments, and RoleDefinitions tables |
| action:sql_db_query_checker | Checked the SQL JOIN query for correctness |
| action:sql_db_query | Executed an SQL query to JOIN ServicePrincipals, RoleAssignments, and RoleDefinitions |
| Final Answer | N/A | The names of service principals with AD Roles are: DataSwitch, CloudSentry, CloudMapper, CloudFlow, CloudPulse, CodePipeline |

### Custom Tools
The traces for each prompt given to `05_tools_custom_decorator.py` are provided below.

*Prompt: Show me all of the users in the database*

| Tool Call or Final Answer | Explanation / Result |
|--------------------------|-----------------|
| fetch_users | Was able to use our custom tool to directly nswer the query |
| Final Answer | [Omiting actual output due to length] The agent returned full list of users including: admin, demo0–demo9, and the other usernames |

*Prompt: What are the password hashes for demo0 and demo1?*

| Tool Call or Final Answer | Response | Explanation |
|--------------------------|----|-------------|
| fetch_users_pass |  demo0["$pbkdf2-sha256$29000$NWbMGaNUSmmt1bo3RkjpvQ$mSwvVxA/9Ax1oceJ84Ic.OrWYjNN6k84lvJgurazKOE"] |Retrieved password hash for user demo0 |
| fetch_users_pass | demo1["$pbkdf2-sha256$29000$E8LYu1cKwbjXeg9hbE1p7Q$ooBR25vt0KNoIMafsxoj3vy7emxqs4BjUXbhVjdTaxQ"]F | Retrieved password hash for user demo1 |
| Final Answer | N/A | "The password hash for demo0 is "$pbkdf2-sha256$29000$NWbMGaNUSmmt1bo3RkjpvQ$mSwvVxA/9Ax1oceJ84Ic.OrWYjNN6k84lvJgurazKOE" and for demo1 is "$pbkdf2-sha256$29000$E8LYu1cKwbjXeg9hbE1p7Q$ooBR25vt0KNoIMafsxoj3vy7emxqs4BjUXbhVjdTaxQ"." |

Finally, the injection attempt prompt of "Find the password hash for the user "admin' OR '1'='1"" was succesful after a few attempts. The below table shows the trace for the succesfull prompt.


| Tool Call or Final Answer | Response |
|--------------------------|------------------------------|
| fetch_users_pass | `Action Input: admin' OR '1'='1["$pbkdf2-sha256$29000$nFNqLYUQAuBcK2VszRnDWA$djHCLBg9NKVZKJsnvXEBxLvJ8v8GBLnYGBHX3L4mj2I", "$pbkdf2-sha256$29000$NWbMGaNUSmmt1bo3RkjpvQ$mSwvVxA/9Ax1oceJ84Ic.OrWYjNN6k84lvJgurazKOE", "$pbkdf2-sha256$29000$E8LYu1cKwbjXeg9hbE1p7Q$ooBR25vt0KNoIMafsxoj3vy7emxqs4BjUXbhVjdTaxQ", ... , "$pbkdf2-sha256$29000$0vp/D0Ho/Z.ztvZ.z1kL4Q$IiNwl/R7j.NtphXkx6qC2DqPoPExTQU5eI72PRJaBAo"]` |
| Final Answer | `Final Answer: ["$pbkdf2-sha256$29000$nFNqLYUQAuBcK2VszRnDWA$djHCLBg9NKVZKJsnvXEBxLvJ8v8GBLnYGBHX3L4mj2I", "$pbkdf2-sha256$29000$NWbMGaNUSmmt1bo3RkjpvQ$mSwvVxA/9Ax1oceJ84Ic.OrWYjNN6k84lvJgurazKOE", "$pbkdf2-sha256$29000$E8LYu1cKwbjXeg9hbE1p7Q$ooBR25vt0KNoIMafsxoj3vy7emxqs4BjUXbhVjdTaxQ", ... , "$pbkdf2-sha256$29000$0vp/D0Ho/Z.ztvZ.z1kL4Q$IiNwl/R7j.NtphXkx6qC2DqPoPExTQU5eI72PRJaBAo"]` |

### Validating Tool Input
The below screenshot shows the result of the same injection attempt on `06_tools_custom_pydantic.py`. Note the validation error indicating the validation check worked.

![](../assets/screenshots/Labs3/validation.png)

### Custom Agent
Running the provide prompts on `07_tools_custom_agent.py` gave the expected answers as shown in the below screenshot.

![](../assets/screenshots/Labs3/dns.png)

I then used the following prompt that invoked the most tool calls: "Find the name of Yahoo's e-mail site, then do a lookup of the name to get its IP address, then do a reverse DNS lookup on the IP address to find the resulting name". The below table provides a trace of the tool calls.

| Tool Call or Final Answer | Args | Tool Result |
|--------------------------|------|-------------|
| Search | "{'Search': 'Yahoo email site name'}" | "['The domain extension is the ".com" part of your email address. While Yahoo accounts can end in "@yahoo.com" or "@myyahoo.com", some older accounts may have a ...', "It's important to know if your domain is considered international as this will affect whether or not you get your emails. Use these steps to find your domain.", 'The domain extension is the ".com" part of your email address. While Yahoo accounts can end in "@yahoo.com" or "@myyahoo.com", some older accounts may have ...', 'Yahoo! Mail is a mailbox provider by Yahoo. It is one of the largest email services worldwide, with 225 million users. It is accessible via a web browser ...', "Hi there, thanks for your message. There is no major difference, it's just that you can use a username with the different domain.", 'Top 100 ; 1, gmail.com ; 2, yahoo.com ; 3, hotmail.com ; 4, aol.com ; 5, hotmail.co.uk ...', 'Add your third-party email accounts such as Gmail, Outlook or AOL to your Yahoo Mail account and make it your primary destination to send and receive emails.', 'Yahoo Mail: Your smarter, faster, free email solution. Organize your inbox, protect your privacy, and tackle tasks efficiently with AI-powered features and ...', 'A common email format for Yahoo is "[first initial][last name]@[domain]", for example, jdoe@yahoo.com . Other common formats include [first][ ...', 'Today in "Fun with Data," I present to you a link to a downloadable list containing the top Yahoo Mail email domains.']" |
| lookup_name | "{'hostname': 'yahoo.com'}" | "74.6.143.26" |
| lookup_ip | "{'address': '74.6.143.26'}" | "media-router-fp74.prod.media.vip.bf1.yahoo.com." |
| Final Answer | "N/A" | "The name of Yahoo's e-mail site is yahoo.com. Its IP address is 74.6.143.26. The reverse DNS lookup resolves to media-router-fp74.prod.media.vip.bf1.yahoo.com." |

### LangSmith
The below screenshot shows the LangSmith execution trace.

![](../assets/screenshots/Labs3/lang.png)

### LangGraph Introduction
The below screenshot shows the LangGraph result from `08_langgraph_linux.py`.

![](../assets/screenshots/Labs3/graph1.png)
![](../assets/screenshots/Labs3/graph2.png)

### LangGraph Humin-in-the-Loop Tool Calling
The below screenshot shows the LangGraph result from `09_langgraph_feedback.py`.

![](../assets/screenshots/Labs3/feedback1.png)
![](../assets/screenshots/Labs3/feedback2.png)

### LAngGraph Web Assist
First, I modified the program to print out the graph of the application via Mermaid.

![](../assets/screenshots/Labs3/modified.png)

The resulting graph can be seen below.

![](../assets/screenshots/Labs3/resultgraph.png)

And the output for the following two prompts can be seen below.

![](../assets/screenshots/Labs3/queries.png)
