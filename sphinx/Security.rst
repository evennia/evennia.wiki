Security
========

Evennia has a few potential attack surfaces.

Web Interface
-------------

| The web interface allows visitors to see an informational page as well
as log into a browser-based telnet client with which to access Evennia.
If you don’t want/need these features, it is best to disable or prevent
access.
| Options for securing:

-  Disable web interface [instructions forthcoming]
-  Firewall external traffic (block port 8000)

Django Admin
~~~~~~~~~~~~

| The Django Admin interface is accessible by adding “/admin” to your
server’s URL (“http://www.xyzserver.com:8000/admin”) and allows
modification of in-game objects. The interface does not mitigate
brute-force attacks.
| Options for securing:

-  Disable web interface [instructions forthcoming]
-  Firewall external traffic [instructions forthcoming]

Telnet
------

Plaintext
~~~~~~~~~

| By nature of the protocol, Telnet transmits passwords and all messages
in plain text. There is no transport-layer security involved– anybody
sitting between you and your server can sniff your password and any
commands entered.
| Options for securing:

-  Enable SSH for your administrative-level account.
-  Enabling SSH for users is a nice option, but if you make it mandatory
   many clients will not be able to connect.

Brute Force
~~~~~~~~~~~

Telnet is easy to script brute-force attacks against, where an attacker
randomly guesses at passwords until they guess correctly. Bots regularly
crawl the internet looking for vulnerable ports and services to launch
automated attacks against. Evennia has rudimentary rate-limiting
measures, but you may want to shore these up using external access
controls.

-  Fail2ban [instructions forthcoming]
-  iptables [instructions forthcoming]

