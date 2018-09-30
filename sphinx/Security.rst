Security
========

| Hackers these days aren’t discriminating. Most attacks are automated
  so if they can find a
| vulnerable server, it doesn’t matter if it belongs to you or to the
  Pentagon. Here are a few tips to
| increase the security of your Evennia install.

disable the web interface
~~~~~~~~~~~~~~~~~~~~~~~~~

| the web interface allows visitors to see an informational page as well
  as log into a browser-based
| telnet client with which to access evennia. django’s security is
  robust, but if you don’t want/need
| these features, and you don’t mind forcing your accounts to use
  standard mud clients like it’s 1996,
| just disable them to eliminate the possibility of future
  vulnerabilities being exploited.

Add the following line to server/conf/settings.py:

::

    WEBSERVER_ENABLED = False

Change your ssh port
~~~~~~~~~~~~~~~~~~~~

| Automated attacks will target port 22 seeing as how it’s the standard
  port for SSH traffic. Also,
| many public wifi hotspots block ssh traffic over port 22 so you might
  not be able to access your
| server from these locations.

| You can mitigate both problems by changing the port used for ssh to
  443, which everybody assumes is
| HTTPS traffic and allows through.

(Ubuntu) In /etc/ssh/sshd\_config, change the following variable:

::

    # What ports, IPs and protocols we listen for
    Port 443

Save, close, then run the following command:

::

    sudo service ssh restart

Set up a firewall
~~~~~~~~~~~~~~~~~

Ubuntu users can make use of the simple ufw utility. Anybody else can
use iptables.

::

    sudo apt-get install ufw
    sudo ufw allow 4000/tcp

Use ONE of the next two commands depending on which port your ssh daemon
is listening on:

::

    sudo ufw allow 22/tcp
    sudo ufw allow 443/tcp

Finally:

::

    sudo ufw logging on
    sudo ufw enable

Now the only two ports open will be ssh on 22 and evennia on 4000.
