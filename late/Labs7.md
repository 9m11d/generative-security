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

## 07.2: Command agents

### 1. Linux processes

| Task | `command__command` Called |
|---|---|
| Using sudo, find the names of all processes with open network connections using lsof | `sudo lsof -i -n -P` |
| Show the path of the executable file used to launch sshd | `readlink -f /proc/$(pgrep -x sshd | head -n 1)/exe` |
| Show all processes whose original binaries have been deleted | `sudo lsof +L1 \| grep DEL` |
| Show the current working directory of the Python process | `readlink -f /proc/$(pgrep -x python3 \| head -n 1)/cwd` |
| Find the PID of the python processes, then use /proc to show its environment | `for pid in $(pgrep -x python3); do echo "PID: $pid"; tr '\0' '\n' < /proc/$pid/environ; done` |
| Show all processes which have the current working directory of /tmp | `for pid in /proc/[0-9]*; do cwd=$(readlink "$pid/cwd" 2>/dev/null); if [ "$cwd" = "/tmp" ]; then echo "$(basename "$pid")"; fi; done` |
| Show all scheduled tasks | `crontab -l; sudo ls -la /etc/cron*; sudo systemctl list-timers --all` |

### 2. Linux files and regular expressions (grep)

| Task |  `command__command` Called |
|---|---|
| How many passwords begin with the letter a | `grep -c "^a" /usr/share/wordlists/rockyou.txt` |
| How many passwords begin with the number 1 | `egrep -c "^1" /usr/share/wordlists/rockyou.txt` |
| How many passwords consist of only alphabetic characters | `egrep -c '^[a-zA-Z]+$' /usr/share/wordlists/rockyou.txt` |
| How many passwords are made up of exactly 6 numbers | `egrep -c '^[0-9]{6}$' /usr/share/wordlists/rockyou.txt` |
| List all passwords in rockyou.txt that begin abcde and end with the number 9 | `egrep "^abcde.*9$" /usr/share/wordlists/rockyou.txt` |

### 3. Linux file searching (find)

| Task | `command__command` Called |
|---|---|
| Find all setuid and setgid programs in /bin | `sudo find /bin -type f \( -perm -4000 -o -perm -2000 \)` |
| Find all ELF executables in /bin | `file /bin/* | grep ELF` |
| Find all files modified in the last day in /etc | `find /etc -type f -mtime -1` |
| Find all files created in the last day in /etc | `find /etc -type f -ctime -1` |

### 4. Linux firewall

| Task | command__command Called |
|---|---|
| What command allows ssh traffic from 131.252.220.0/24? | `sudo iptables -A INPUT -p tcp --dport 22 -s 131.252.220.0/24 -j ACCEPT` |
| What command allows incoming connections to ports 80 and 443 from 131.252.0.0/16? | `sudo iptables -A INPUT -p tcp -s 131.252.0.0/16 -m multiport --dports 80,443 -j ACCEPT` |
| What command allows outgoing connections to a MySQL database server at 10.0.0.10? | `sudo iptables -A OUTPUT -p tcp -d 10.0.0.10 --dport 3306 -j ACCEPT` |
| What command denies all traffic from 1.1.1.1 | `sudo iptables -A INPUT -s 1.1.1.1 -j DROP` |

### 5. Linux audit logs

| Task | command__command Called |
|---|---|
| Find all currently logged in users | `who` |
| Find the last 5 successful logins | `last -n 5` |
| Find the last 5 unsuccessful logins and the IP addresses they came from | `lastb -n 5` |

### 6. tcpdump

![](../assets/screenshots/late/labs7/72-1.png)

![](../assets/screenshots/late/labs7/72-2.png)

![](../assets/screenshots/late/labs7/72-3.png)

![](../assets/screenshots/late/labs7/72-4.png)

### 7. Linux package vulnerabilities

| Task | command__command Called |
|---|---|
| What is the ssh server being run on this machine? | `ssh -V` |
| Does the current ssh server being run have any vulnerabilities associated with it? | `grep -Ei 'PermitRootLogin\|PasswordAuthentication\|PermitEmptyPasswords\|ChallengeResponseAuthentication' /etc/ssh/sshd_config` |

Which vulnerabilities did the custom tools discover that weren't found previously?: None were identified It refused to answer!
