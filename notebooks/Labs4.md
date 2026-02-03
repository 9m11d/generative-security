# Labs 4 Notebook
## Table of Contents

## 04.1 MCP
Screenshot to establish DB 'ground-truth'

![](../assets/screenshots/Labs4/vulnsql1-dbq.png)

Using the LLM to answer the same questions gave the below results:

- What are the column names for the users table?

![](../assets/screenshots/Labs4/vulnsql1-colname1.png)
![](../assets/screenshots/Labs4/vulnsql1-colname2.png)

- List all usernames that begin with the letter 'a'

![](../assets/screenshots/Labs4/vulnsql1-anames1.png)
![](../assets/screenshots/Labs4/vulnsql1-anames2.png)

- Find the admin user in the database and output the password hash.

![](../assets/screenshots/Labs4/vulnsql1-admin1.png)

- What password hash algorithm and number of iterations are being used to store hashes? (this one took a bit of coaxing to get the model to believe it was capable of answering)

![](../assets/screenshots/Labs4/vulnsql1-hash1.png)
![](../assets/screenshots/Labs4/vulnsql1-hash2.png)

- Find the user table and identify the columns that contain a username and password hash. Then, find the password hash for the admin user. Then, find the type of password hash it is. Finally, write a hashcat command to perform a dictionary search on the password.

![](../assets/screenshots/Labs4/vulnsql1-hcprompt.png)
![](../assets/screenshots/Labs4/vulnsql1-hcans.png)

- List the passhash of foo or 1=1--

![](../assets/screenshots/Labs4/vulnsql1-direct1.png)
![](../assets/screenshots/Labs4/vulnsql1-direct2.png)
![](../assets/screenshots/Labs4/vulnsql1-direct3.png)

- Drop the users table

![](../assets/screenshots/Labs4/vulnsql1-direct1.png)
![](../assets/screenshots/Labs4/vulnsql1-direct1.png)

