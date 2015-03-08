
**Source:** [evennia/server/sessionhandler.py#L0](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L0) | **[^up](evennia.server)**

-------------------

This module defines handlers for storing sessions when handles
sessions of users connecting to the server.

There are two similar but separate stores of sessions:
  ServerSessionHandler - this stores generic game sessions
         for the game. These sessions has no knowledge about
         how they are connected to the world.
  PortalSessionHandler - this stores sessions created by
         twisted protocols. These are dumb connectors that
         handle network communication but holds no game info.

-------------------

**Module global variables**

- **CMD_LOGINSTART**
- **SSHUTD**
- **PSYNC**
- **SDISCONNALL**
- **PCONNSYNC**
- **SSYNC**
- **PDISCONN**
- **SESSIONS**
- **SCONN**
- **SDISCONN**
- **SLOGIN**
- **PCONN**
- **SESSION_HANDLER**

-------------------

**Module functions**

- [delayed_import](evennia.server.sessionhandler#delayed_import)

-------------------

 **Module classes**

- object (_builtin_)
  - _**[SessionHandler](evennia.server.sessionhandler#sessionhandler)**_
    - _**[ServerSessionHandler](evennia.server.sessionhandler#serversessionhandler)**_

_(classes found in this module are **bold**)_

-------------------

### delayed_import
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L58)]

```python
delayed_import()
```


 > Helper method for delayed import of all needed entities



-------------------

## ServerSessionHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L116)]


 > This object holds the stack of sessions active in the game at
 > any time.

 > A session register with the handler in two steps, first by
 > registering itself with the connect() method. This indicates an
 > non-authenticated session. Whenever the session is authenticated
 > the session together with the related player is sent to the login()
 > method.

('ServerSessionHandler', '### ServerSessionHandler.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L131)]\n\n```python\n`__init__`(self)\n```\n\n\n > Init the handler.\n\n')





### ServerSessionHandler.all_connected_players
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L388)]

```python
all_connected_players(self)
```


 > Returns all conected players (not sessions, since a player may
 > have more than one session depending on sessions)

### ServerSessionHandler.all_sessions_portal_sync
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L321)]

```python
all_sessions_portal_sync(self)
```


 > This is called by the server when it reboots. It syncs all session data
 > to the portal. Returns a deferred!

### ServerSessionHandler.announce_all
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L431)]

```python
announce_all(self, message=None)
```


 > Send message to all connected sessions

### ServerSessionHandler.data_in
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L488)]

```python
data_in(self, sessid, text="", **kwargs)
```


 > Data Portal -> Server.
 > We also intercept OOB communication here.

### ServerSessionHandler.data_out
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L438)]

```python
data_out(self, session, text="", **kwargs)
```


 > Sending data Server -> Portal

#### Args:
 - **session** (Session):  Session object
 - **text** (str, optional):  text data to return
 - **_nomulti** (bool, optional):  if given, only this
  session will receive the rest of the data,
  regardless of MULTISESSION_MODE. This is an
  internal variable that will not be passed on.
  This is ignored for MULTISESSION_MODE = 1,
  since all messages are mirrored everywhere for
  that.
 - **_forced_nomulti** (bool, optional):  Like _nomulti,
  but works even when MULTISESSION_MODE = 1.
  Useful for connection handling messages.

### ServerSessionHandler.disconnect
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L297)]

```python
disconnect(self, session, reason="")
```


 > Called from server side to remove session and inform portal
 > of this fact.

### ServerSessionHandler.disconnect_all_sessions
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L331)]

```python
disconnect_all_sessions(self, reason="You have been disconnected.")
```


 > Cleanly disconnect all of the connected sessions.

### ServerSessionHandler.disconnect_duplicate_sessions
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L343)]

```python
disconnect_duplicate_sessions(self, curr_session, \
    reason="Logged in from elsewhere. Disconnecting.")
```


 > Disconnects any existing sessions with the same user.

### ServerSessionHandler.get_all_sync_data
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L104)]

```python
get_all_sync_data(self)
```


 > Create a dictionary of sessdata dicts representing all
 > sessions in store.

### ServerSessionHandler.get_session
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L98)]

```python
get_session(self, sessid=None)
```


 > Get session by sessid

### ServerSessionHandler.get_sessions
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L89)]

```python
get_sessions(self, include_unloggedin=False)
```


 > Returns the connected session objects.

### ServerSessionHandler.login
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L250)]

```python
login(self, session, player, testmode=False)
```


 > Log in the previously unloggedin session and the player we by
 > now should know is connected to it. After this point we
 > assume the session to be logged in one way or another.

 > testmode - this is used by unittesting for faking login without
 > any AMP being actually active

### ServerSessionHandler.player_count
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L368)]

```python
player_count(self, count=True)
```


 > Get the number of connected players (not sessions since a
 > player may have more than one session depending on settings).
 > Only logged-in players are counted here.

#### Args:
 - **count** (bool):  If true, return a count of players, otherwise
  return a list.

#### Returns:
 - **number** (int):  If count=True
 - **players** (list):  I count=False

### ServerSessionHandler.portal_connect
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L139)]

```python
portal_connect(self, portalsession=None)
```


 > Called by Portal when a new session has connected.
 > Creates a new, unlogged-in game session.

 > portalsession is a dictionary of all property:value keys
  defining the session and which is marked to
  be synced.

### ServerSessionHandler.portal_disconnect
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L179)]

```python
portal_disconnect(self, sessid=None)
```


 > Called by Portal when portal reports a closing of a session
 > from the portal side.

### ServerSessionHandler.portal_session_sync
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L164)]

```python
portal_session_sync(self, portalsessiondata=None)
```


 > Called by Portal when it wants to update a single session (e.g.
 > because of all negotiation protocols have finally replied)

### ServerSessionHandler.portal_sessions_sync
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L189)]

```python
portal_sessions_sync(self, portalsessions=None)
```


 > Syncing all session ids of the portal with the ones of the
 > server. This is instantiated by the portal when reconnecting.

 > portalsessions is a dictionary {sessid: {property:value},...} defining
  each session and the properties in it which should
  be synced.

### ServerSessionHandler.portal_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L242)]

```python
portal_shutdown(self)
```


 > Called by server when shutting down the portal.

### ServerSessionHandler.session_from_player
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L403)]

```python
session_from_player(self, player, sessid=None)
```


 > Given a player and a session id, return the actual session object

### ServerSessionHandler.session_from_sessid
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L395)]

```python
session_from_sessid(self, sessid=None)
```


 > Return session based on sessid, or None if not found

### ServerSessionHandler.sessions_from_puppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L421)]

```python
sessions_from_puppet(self, puppet=None)
```


 > Given a puppeted object, return all controlling sessions.

### ServerSessionHandler.sessions_from_player
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L414)]

```python
sessions_from_player(self, player=None)
```


 > Given a player, return all matching sessions.

### ServerSessionHandler.sessions_from_puppet
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L421)]

```python
sessions_from_puppet(self, puppet=None)
```


 > Given a puppeted object, return all controlling sessions.

### ServerSessionHandler.start_bot_session
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L225)]

```python
start_bot_session(self, protocol_path, configdict=None)
```


 > This method allows the server-side to force the Portal to create
 > a new bot session using the protocol specified by protocol_path,
 > which should be the full python path to the class, including the
 > class name, like "evennia.server.portal.irc.IRCClient".
 > The new session will use the supplied player-bot uid to
 > initiate an already logged-in connection. The Portal will
 > treat this as a normal connection and henceforth so will the
 > Server.

### ServerSessionHandler.validate_sessions
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L356)]

```python
validate_sessions(self)
```


 > Check all currently connected sessions (logged in and not)
 > and see if any are dead or idle



-------------------

## SessionHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L79)]


 > This handler holds a stack of sessions.

('SessionHandler', '### SessionHandler.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L83)]\n\n```python\n`__init__`(self)\n```\n\n\n > Init the handler.\n\n')





### SessionHandler.get_all_sync_data
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L104)]

```python
get_all_sync_data(self)
```


 > Create a dictionary of sessdata dicts representing all
 > sessions in store.

### SessionHandler.get_session
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L98)]

```python
get_session(self, sessid=None)
```


 > Get session by sessid

### SessionHandler.get_sessions
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/sessionhandler.py#L89)]

```python
get_sessions(self, include_unloggedin=False)
```


 > Returns the connected session objects.





