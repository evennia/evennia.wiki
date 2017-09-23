Client APIs
===========

*Page under development - not yet finished.*

Evennia allows users to connect to it via several different client
types, all of which can connect and co-exist simultaneously. This page
summarizes the various client APIs. The client communication API marks
is one end point of the Evennia `message path`_.

Websocket / JSON
----------------

Evennia’s native client API is using `websockets`_ to transmit
`JSON`_-structured data from Evennia to the client. The port used for
websocket communication is defined by ``settings.WEBSOCKET_CLIENT_PORT``
and defaults to ``4005``.

Note that Evennia implements a client-side javascript library
`evennia/web/webclient/static/js/evennia.js`_. This has no game or
gui-specific parts and just focuses on correctly handling all JSON
communication with Evennia, making all messages available as named
javascript events you can attach callbacks to. The `evennia\_gui.js`_ in
the same location is the default client gui. If you want to make your
own webclient implementation you should usually not need to bother with
JSON parsing and *only* replace the gui part, letting ``evennia.js``
handle the details. The information in this section is if you want to
send/receive direct JSON data from some application, bypassing also the
``evennia.js`` library.

The JSON data Evennia sends and receives are always a JSON array on this
form:

::

     ["cmdname", [arg, arg2,...], {key:val, key: val}]

That is, the name string of the command instruction to send, followed by
an array of arguments and a JSON object for its keyword arguments. All
parts must be sent, even if they are empty. Ingoing data will be
converted to a Python function call and handled by an Evennia `Input
function`_ while outgoing data is expected to be parsed and understood
by the client receiver (usually ``evennia.js``).

Below are the events sent and understood by default Evennia. To add new
ones, just add new `input funcs`_ server-side and expand the events
handled client-side.

-  ``["text", ["command args"], {}]`` - Sent by both server and client.
   All traditional telnet-command line text input/output is sent through
   this instruction.
-  ``["logged_in", [], {}]`` - Sent by server when the connected session
   has authenticated. It can be used by the client to, say, fetch
   server-side gui settings.
-  ``["browser_sessid", ["sessidhash"], {}`` - Sent by client, supplying
   the browser session hash. This will be used by Evennia to auto-login
   already authenticated sessions.
-  ``["echo", ["text"], {}]`` - Sent by client, then returned by server
   identically. Meant for testing.
-  ``["login", [], {"name": "myname", "password": "mypassword"]`` - Sent
   by client. Logs in as “myname”. Note that this sends the password in
   plain-text at this point.
-  ``["client_options", [], {"get": true}]`` - Sent by client. This will
   return the current client options as
   ``["client_options", [], {"XTERM256":true, "MXP":false,...}]``.
-  ``["client_options", [], {"XTERM256":false, ...}]``. Sent by client.
   If “get” keyword is not in the kwargs, the client instead set/update
   client parameters.
-  ``["get_input_funcs", [], {}]`` - Sent by client. Returns all
   available input functions on the server along with their docstrings:
   ``["get_input_funcs", [], {"echo": "Echo test function",...}]``.
-  ``["get_value", [], {"name": "desc"}]`` - Sent by client. Returns the
   value of a given property on the session’s Character (or Account if
   currently not puppeting). Returns
   ``[get_value, [], {"name": "desc", "value": "This is ..."}]``. Note
   that not all properties are available to receive this way, the
   allowed ones must be specified in the inputfunc, server side.
-  ``["repeat", [], {"callback": "funcname", "interval": 10}``. Sent by
   client. This will trigger a ticker operating on a specific
   ``callback`` every ``interval`` seconds. Allowed callback names must
   be supplied to the input function server side (these will be echoed
   back in a text message if a wrong one is given).
-  ``["unrepeat", [], {"callback": "funcname", "interval": 10}``. Sent
   by client. Stop repeating a ticker previously started with the repeat
   command.
-  ``["monitor", [], {"name": "myprop"}`` - Sent by client. Set up
   monitoring on the named property or Attribute. Whenever this property
   *changes* the event
   ``["monitor", [], {"name": "myprop", "value", "newvalue"}]`` will be
   sent by the server. The properties possible to monitor must be
   specified in the inputfunc, server side.
-  ``["unmonitor". [], {"name": "myprop"}`` - Sent by client. Turn off
   monitoring.

Examples:

::

    ["text", ["look here"], {}]        # - client in
    ["text", ["You see a ..."], {}]    # - server return 
    # Show image (assuming client supports it):
    ["showimage", ["http://myimage/img.jpg"], {"caption": "My image."}]
    # Update a status bar (if the client supports it)
    ["statusbar", [], {"health": 19, "stamina": 14, "mana": 12}] 

Telnet/TelnetSSL / GMCP
-----------------------

Telnet/TelnetSSL / MSDP
-----------------------

SSH
---

The SSH port, available if ``settings.SSH_ENABLED`` is ``True`` and
defaulting to port ``4004``, offers encrypted communication from an SSH
client. It also requires the setup of the correct SSH credentials. Since
there are no known MUD-specific SSH clients, SSH communication is
limited to text only

.. _message path: Messagepath.html
.. _websockets: https://en.wikipedia.org/wiki/WebSocket
.. _JSON: https://en.wikipedia.org/wiki/JSON
.. _evennia/web/webclient/static/js/evennia.js: https://github.com/evennia/evennia/blob/master/evennia/web/webclient/static/webclient/js/evennia.js
.. _evennia\_gui.js: https://github.com/evennia/evennia/blob/master/evennia/web/webclient/static/webclient/js/evennia_gui.js
.. _Input function: Inputfunc
.. _input funcs: Inputfuncs.html
