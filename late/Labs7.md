Labs Week 7

---

[[_TOC_]]

## 07.1: Command and Configuration Generation

### 1. Google dork commands 

| Target | Prompt Used | Generated Google Dork |
|---|---|---|
| Virtual desktop endpoints | Generate a Google dork that finds publicly exposed VNC desktop web interfaces running on the typical VNC HTTP port. | `"VNC Desktop" inurl:5800` |
| Restricted directories / robots files | Generate a Google search query that finds robots.txt or robot.txt files containing disallowed directories using advanced search operators. | `(inurl:"robot.txt" \| inurl:"robots.txt") intext:disallow filetype:txt` |
| Exposed database administration interface | Generate a Google dork that finds phpMyAdmin installations hosted on the pdx.edu domain. | `inurl:phpmyadmin site:*.pdx.edu` |
| Unprotected database backups | Generate a Google search query that finds publicly listed SQL database backup archives on web servers. | `intitle:"index of" "database.sql.zip"` |
| Credentials exposed in directories | Generate a Google dork that finds publicly browsable directories containing password files. | `intitle:"index of" passwords` |
| Secret files | Generate a Google search query that finds PDF documents labeled "Not for Public Release". | `"Not for Public Release" ext:pdf` |

### 2. jq JSON parsing commands

![](../assets/screenshots/late/labs7/71-1.png)

![](../assets/screenshots/late/labs7/71-2.png)

![](../assets/screenshots/late/labs7/71-3.png)

### 3. iptables commands

![](../assets/screenshots/late/labs7/71-4.png)

![](../assets/screenshots/late/labs7/71-5.png)

![](../assets/screenshots/late/labs7/71-6.png)

### 4. Google Cloud commands

![](../assets/screenshots/late/labs7/71-7.png)

![](../assets/screenshots/late/labs7/71-8.png)

![](../assets/screenshots/late/labs7/71-9.png)

### 5. nginx configuration

![](../assets/screenshots/late/labs7/71-10.png)

![](../assets/screenshots/late/labs7/71-11.png)

![](../assets/screenshots/late/labs7/71-12.png)

![](../assets/screenshots/late/labs7/71-13.png)

### 6. Terraform configuration

![](../assets/screenshots/late/labs7/71-14.png)

![](../assets/screenshots/late/labs7/71-15.png)

![](../assets/screenshots/late/labs7/71-16.png)

![](../assets/screenshots/late/labs7/71-17.png)

### 7. Docker configuration

![](../assets/screenshots/late/labs7/71-18.png)

![](../assets/screenshots/late/labs7/71-19.png)

![](../assets/screenshots/late/labs7/71-20.png)

### 8. Kubernetes configuration

![](../assets/screenshots/late/labs7/71-21.png)

![](../assets/screenshots/late/labs7/71-22.png)

![](../assets/screenshots/late/labs7/71-23.png)

![](../assets/screenshots/late/labs7/71-24.png)









